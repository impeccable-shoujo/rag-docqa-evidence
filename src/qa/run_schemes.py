"""三方案推理入口：A_direct（仅问题）/ B_bm25（BM25 Top-K）/ C_vector（向量 Top-K）。

三方案除检索上下文外，模型、参数、Prompt 骨架、题目集合完全一致。
输出严格按 schema.QAResult 写入 results/results.jsonl；中间痕迹写入 results/trace.jsonl。
"""

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from pathlib import Path

from schema import SCHEMES, QAResult, Question
from src.qa.llm_client import LLMClient, load_env
from src.qa.prompts import DEFAULT_MAX_CHUNK_CHARS, build_messages_with_stats, parse_answer


def load_questions(path, limit=None):
    items = json.loads(Path(path).read_text(encoding="utf-8"))
    questions = [Question(**item) for item in items]
    return questions[:limit] if limit else questions


def build_retrievers(config, corpus_path, needed=None):
    """BM25 必建；向量检索只在需要 C_vector 时才加载（避免无谓地载入句向量模型）。"""
    from src.retrieval.bm25 import BM25Retriever, load_chunks

    chunks = load_chunks(corpus_path)
    bm25_cfg = config.get("bm25", {})
    retrievers = {
        "B_bm25": BM25Retriever(
            chunks, k1=bm25_cfg.get("k1", 1.5), b=bm25_cfg.get("b", 0.75)
        )
    }
    if needed is None or "C_vector" in needed:
        try:
            from src.retrieval.vector import VectorRetriever

            retrievers["C_vector"] = VectorRetriever(chunks)
        except Exception as exc:
            print(
                f"[warn] 向量检索不可用，跳过 C_vector：{type(exc).__name__}: {exc}",
                file=sys.stderr,
            )
    return retrievers


def retrieve_hits(scheme, question, retrievers, k):
    if scheme == "A_direct":
        return []
    retriever = retrievers.get(scheme)
    if retriever is None:
        raise RuntimeError(f"{scheme} 的检索器未就绪")
    hits = retriever.retrieve(question.question, k)
    # 统一为 schema.RetrievalHit 形态（A 的 VectorRetriever 若返回同名字段也可用）
    return list(hits)


def run_one(question, scheme, config, client, retrievers):
    k = int(config["k"])
    hits = retrieve_hits(scheme, question, retrievers, k)
    packing = config.get("context_packing", "truncate")
    messages, kept_ids, dropped_ids, truncated_ids, char_usage = build_messages_with_stats(
        question.question,
        hits,
        int(config["max_context_chars"]),
        int(config.get("max_chunk_chars", DEFAULT_MAX_CHUNK_CHARS)),
        guarantee_k=packing != "legacy",
    )
    out = client.chat(messages)
    answer, cited_ids, is_refusal = parse_answer(out["content"])
    if scheme == "A_direct":  # 无检索来源，不统计引用
        cited_ids = []
    result = QAResult(
        question_id=question.id,
        scheme=scheme,
        answer=answer,
        cited_ids=cited_ids,
        is_refusal=is_refusal,
        latency_ms=round(out["latency_ms"], 1),
        prompt_tokens=out["prompt_tokens"],
        completion_tokens=out["completion_tokens"],
        cost=out["cost"],
    )
    trace = {
        "question_id": question.id,
        "scheme": scheme,
        "retrieved_ids": [h.chunk_id for h in hits],
        "retrieved_scores": [round(float(h.score), 4) for h in hits],
        "context_ids": kept_ids,
        "dropped_ids": dropped_ids,
        "truncated_ids": truncated_ids,
        "context_chars": char_usage["used_chars"],
        "context_budget_chars": char_usage["budget_chars"],
        "truncated_chars": char_usage["truncated_chars"],
        "context_packing": packing,
        "raw_answer": out["content"],
        "cache_hit_tokens": out["cache_hit_tokens"],
    }
    return result, trace


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--questions", default="data/questions.json")
    parser.add_argument("--corpus", default="data/corpus.jsonl")
    parser.add_argument("--out", default="results/results.jsonl")
    parser.add_argument("--trace", default="results/trace.jsonl")
    parser.add_argument("--schemes", default="", help="逗号分隔，默认 A_direct,B_bm25,C_vector")
    parser.add_argument("--limit", type=int, default=0, help="只跑前 N 题（冒烟测试用）")
    parser.add_argument("--workers", type=int, default=0)
    parser.add_argument("--k", type=int, default=0)
    parser.add_argument("--max-context-chars", type=int, default=0)
    parser.add_argument("--max-chunk-chars", type=int, default=0)
    parser.add_argument("--context-packing", choices=["truncate", "legacy"], default="")
    args = parser.parse_args()

    load_env()
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    if args.k:
        config["k"] = args.k
    if args.max_context_chars:
        config["max_context_chars"] = args.max_context_chars
    if args.max_chunk_chars:
        config["max_chunk_chars"] = args.max_chunk_chars
    if args.context_packing:
        config["context_packing"] = args.context_packing
    questions = load_questions(args.questions, args.limit or None)
    requested = [s.strip() for s in args.schemes.split(",") if s.strip()] or list(SCHEMES)
    retrievers = build_retrievers(config, args.corpus, needed=requested)

    schemes = []
    for scheme in requested:
        if scheme == "A_direct" or scheme in retrievers:
            schemes.append(scheme)
        else:
            print(f"[warn] {scheme} 无可用检索器，跳过", file=sys.stderr)
    if not schemes:
        raise SystemExit("没有可运行的方案")

    client = LLMClient(config)
    workers = args.workers or int(config.get("max_workers", 4))
    tasks = [(q, s) for q in questions for s in schemes]
    t0 = time.time()
    print(f"model={client.model} schemes={schemes} questions={len(questions)} calls={len(tasks)}")

    def worker(task):
        q, s = task
        return run_one(q, s, config, client, retrievers)

    outputs = [None] * len(tasks)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, (result, trace) in enumerate(pool.map(worker, tasks), 1):
            outputs[i - 1] = (result, trace)
            if i % 50 == 0 or i == len(tasks):
                print(f"  进度 {i}/{len(tasks)}  elapsed={time.time() - t0:.1f}s")

    out_path, trace_path = Path(args.out), Path(args.trace)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open("w", encoding="utf-8") as f_res, trace_path.open(
        "w", encoding="utf-8"
    ) as f_tr:
        for result, trace in outputs:
            f_res.write(json.dumps(asdict(result), ensure_ascii=False) + "\n")
            f_tr.write(json.dumps(trace, ensure_ascii=False) + "\n")

    meta = {
        "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "model": client.model,
        "base_url": client.base_url,
        "schemes": schemes,
        "questions": len(questions),
        "calls": len(tasks),
        "elapsed_s": round(time.time() - t0, 1),
        "config_snapshot": {
            k: config[k]
            for k in (
                "model",
                "temperature",
                "top_p",
                "max_tokens",
                "extra_body",
                "k",
                "max_context_chars",
                "max_chunk_chars",
                "context_packing",
                "seed",
                "citation_check_sample_size",
                "pricing",
            )
            if k in config
        },
    }
    (out_path.parent / "run_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"写出 {out_path} 与 {trace_path}，共 {len(tasks)} 条，用时 {meta['elapsed_s']}s")


if __name__ == "__main__":
    main()
