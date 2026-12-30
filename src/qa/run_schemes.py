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
from src.qa.llm_client import ContentFilterError, LLMClient, load_env
from src.qa.prompts import build_messages_with_stats, parse_answer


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
        except Exception as exc:  # 成员 A 尚未交付向量检索时优雅降级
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


def _packing(config):
    """当前档位的打包参数：兼容契约键名 max_chunk_chars / context_packing 与旧键名 per_chunk_chars。"""
    max_chunk = int(config.get("max_chunk_chars", config.get("per_chunk_chars", 800)))
    packing = config.get("context_packing", "truncate")
    return max_chunk, packing, packing != "legacy"


def _pack(question, hits, config):
    max_chars = int(config["max_context_chars"])
    max_chunk, packing, guarantee_k = _packing(config)
    messages, kept, dropped, truncated, usage = build_messages_with_stats(
        question.question, hits, max_chars, max_chunk, guarantee_k=guarantee_k
    )
    packed = {
        "text": messages[1]["content"],
        "kept": kept,
        "dropped": dropped,
        "truncated": truncated,
        "chars": usage["used_chars"],
        "used_chars": usage["used_chars"],
        "budget_chars": usage["budget_chars"],
        "truncated_chars": usage["truncated_chars"],
        "budget_exceeded": False,
    }
    return messages, packed


def _chat_with_fallback(question, scheme, hits, config, client, retrievers):
    """内容审核兜底（issue #5 新增，三方案同口径记录）。

    B/C 的上下文若触发平台内容审核（HTTP 400），逐个单段定位违规片段，
    将其剔除并用排名更靠后的检索结果顺位补足到 K 段后再调用一次；
    若仍被拦截（或 A_direct 仅问题本身被拦截），按统一口径记为系统拒答并在 trace 登记。
    返回 (out 或 None, 最终 hits, packed, fallback_info 或 None)。
    """
    k = int(config["k"])
    messages, packed = _pack(question, hits, config)
    try:
        return client.chat(messages), hits, packed, None
    except ContentFilterError:
        if scheme == "A_direct" or not hits:
            return None, hits, packed, {"content_filter_unresolved": True, "content_filter_skipped_ids": []}
        bad = set()
        for h in hits:
            probe, _ = _pack(question, [h], config)
            try:
                client.chat(probe)
            except ContentFilterError:
                bad.add(h.chunk_id)
        if not bad:
            bad = {hits[-1].chunk_id}  # 单段都通过而组合被拦：保守剔除排名最后一段
        kept = [h for h in hits if h.chunk_id not in bad]
        seen = {h.chunk_id for h in hits} | bad
        backfilled = []
        for h in retrievers[scheme].retrieve(question.question, k + len(bad) + 2):
            if len(kept) >= k:
                break
            if h.chunk_id in seen:
                continue
            kept.append(h)
            seen.add(h.chunk_id)
            backfilled.append(h.chunk_id)
        messages, packed = _pack(question, kept, config)
        info = {"content_filter_skipped_ids": sorted(bad), "content_filter_backfilled": backfilled}
        try:
            return client.chat(messages), kept, packed, info
        except ContentFilterError:
            info["content_filter_unresolved"] = True
            return None, kept, packed, info


def run_one(question, scheme, config, client, retrievers):
    k = int(config["k"])
    max_chunk_chars, packing, _ = _packing(config)
    hits = retrieve_hits(scheme, question, retrievers, k)
    # 按段截断 + 保证保留 K 段（issue #5）：返回打包信息，替代旧的「整段丢弃」
    t0 = time.perf_counter()
    out, final_hits, packed, filter_info = _chat_with_fallback(question, scheme, hits, config, client, retrievers)
    if out is None:  # 内容审核未能解除：统一记为系统拒答
        answer, cited_ids, is_refusal = "无法回答", [], True
        latency_ms = (time.perf_counter() - t0) * 1000
        prompt_tokens = completion_tokens = cache_hit = 0
        cost, raw = 0.0, ""
    else:
        answer, cited_ids, is_refusal = parse_answer(out["content"])
        latency_ms = out["latency_ms"]
        prompt_tokens, completion_tokens = out["prompt_tokens"], out["completion_tokens"]
        cache_hit = out["cache_hit_tokens"]
        cost, raw = out["cost"], out["content"]
    if scheme == "A_direct":  # 无检索来源，不统计引用
        cited_ids = []
    result = QAResult(
        question_id=question.id,
        scheme=scheme,
        answer=answer,
        cited_ids=cited_ids,
        is_refusal=is_refusal,
        latency_ms=round(latency_ms, 1),
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        cost=cost,
    )
    trace = {
        "question_id": question.id,
        "scheme": scheme,
        "k": k,
        "max_context_chars": int(config["max_context_chars"]),
        "max_chunk_chars": max_chunk_chars,
        "per_chunk_chars": max_chunk_chars,
        "context_packing": packing,
        "retrieved_ids": [h.chunk_id for h in hits],
        "retrieved_scores": [round(float(h.score), 4) for h in hits],
        "context_ids": packed["kept"],
        "dropped_ids": packed["dropped"],
        "truncated_ids": packed["truncated"],
        # 契约字段（issue #5 §7）：context_chars = 实际占用字符数，context_budget_chars = 上限，truncated_chars = 被截掉的字符数
        "context_chars": packed["used_chars"],
        "context_budget_chars": packed["budget_chars"],
        "truncated_chars": packed["truncated_chars"],
        "used_context_chars": packed["used_chars"],
        "context_budget_exceeded": packed["budget_exceeded"],
        "raw_answer": raw,
        "cache_hit_tokens": cache_hit,
    }
    if filter_info:
        trace["content_filter"] = filter_info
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
    parser.add_argument("--k", type=int, default=0, help="覆写 config.json 的检索条数 K")
    parser.add_argument("--max-context-chars", type=int, default=0, help="覆写 config.json 的上下文长度上限")
    parser.add_argument("--per-chunk-chars", "--max-chunk-chars", dest="max_chunk_chars", type=int, default=0,
                        help="覆写每段截断上限（按段截断打包；契约名 --max-chunk-chars）")
    parser.add_argument("--context-packing", choices=["truncate", "legacy"], default="",
                        help="覆写打包方式：truncate=按段截断保 K 段（默认），legacy=旧档位整段丢弃")
    args = parser.parse_args()

    load_env()
    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    overrides = {}
    if args.k:
        config["k"] = overrides["k"] = args.k
    if args.max_context_chars:
        config["max_context_chars"] = overrides["max_context_chars"] = args.max_context_chars
    if args.max_chunk_chars:
        config["max_chunk_chars"] = config["per_chunk_chars"] = overrides["max_chunk_chars"] = args.max_chunk_chars
    if args.context_packing:
        config["context_packing"] = overrides["context_packing"] = args.context_packing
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

    max_chunk_chars, packing, _ = _packing(config)
    meta = {
        "finished_at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "model": client.model,
        "base_url": client.base_url,
        "schemes": schemes,
        "questions": len(questions),
        "calls": len(tasks),
        "elapsed_s": round(time.time() - t0, 1),
        "k": int(config["k"]),
        "max_context_chars": int(config["max_context_chars"]),
        "max_chunk_chars": max_chunk_chars,
        "per_chunk_chars": max_chunk_chars,
        "context_packing": packing,
        "config_overrides": overrides,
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
                "per_chunk_chars",
                "context_packing",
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
