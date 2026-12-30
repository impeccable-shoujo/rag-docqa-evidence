"""最小演示入口：输入问题 → 显示带编号的召回片段 → 输出答案与引用高亮。

用法：
    python -m demo.app --question "When did Beyonce start becoming popular?"
    python -m demo.app                      # 交互模式，逐行输入问题
    python -m demo.app --no-llm             # 只看检索结果，不调用模型
"""

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.qa.llm_client import LLMClient, load_env  # noqa: E402
from src.qa.prompts import CITATION_RE, build_messages_with_stats, parse_answer  # noqa: E402
from src.qa.run_schemes import build_retrievers  # noqa: E402

YELLOW = "\033[1;33m"
CYAN = "\033[36m"
DIM = "\033[2m"
RESET = "\033[0m"


def highlight_citations(answer, enabled=True):
    if not enabled:
        return answer
    return CITATION_RE.sub(lambda m: f"{YELLOW}{m.group(0)}{RESET}", answer)


def answer_question(question, config, retrievers, client, scheme="B_bm25", k=None, show_llm=True):
    k = k or int(config["k"])
    hits = [] if scheme == "A_direct" else retrievers[scheme].retrieve(question, k)
    print(f"\n{'-' * 70}\n问题：{question}\n方案：{scheme}  检索条数：{k}\n{'-' * 70}")
    if hits:
        print("召回片段（Top-K）：")
        for hit in hits:
            snippet = " ".join(hit.text.split())[:150]
            print(f"  {CYAN}[{hit.chunk_id}]{RESET} score={hit.score:.3f}  {snippet}...")
    else:
        print(f"{DIM}召回片段：（无，方案 A 直接作答）{RESET}")
    if not show_llm:
        return None
    max_chunk = int(config.get("max_chunk_chars", config.get("per_chunk_chars", 800)))
    messages, kept, dropped, truncated, usage = build_messages_with_stats(
        question, hits, int(config["max_context_chars"]), max_chunk
    )
    if hits:
        print(
            f"上下文打包：保留 {len(kept)}/{len(hits)} 段（按段截断上限 {max_chunk} 字符），"
            f"截断 {len(truncated)} 段，上下文 {usage['used_chars']} 字符 / 上限 {config['max_context_chars']}"
        )
    out = client.chat(messages)
    answer, cited, is_refusal = parse_answer(out["content"])
    if scheme == "A_direct":
        cited = []
    print("\n模型原始输出：", out["content"])
    print("答案（引用高亮）：", highlight_citations(out["content"]))
    print(
        f"解析：answer={answer!r}  refusal={is_refusal}  cited_ids={cited}  "
        f"latency={out['latency_ms']:.0f}ms  prompt_tokens={out['prompt_tokens']}  "
        f"completion_tokens={out['completion_tokens']}  cost={out['cost']:.6f}CNY"
    )
    return {"hits": hits, "raw": out["content"], "answer": answer, "cited_ids": cited, "is_refusal": is_refusal}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--corpus", default="data/corpus.jsonl")
    parser.add_argument("--scheme", default="B_bm25", choices=["A_direct", "B_bm25", "C_vector"])
    parser.add_argument("--question", default="")
    parser.add_argument("--k", type=int, default=0)
    parser.add_argument("--no-llm", action="store_true", help="只展示检索片段，不调用模型")
    args = parser.parse_args()

    load_env(ROOT / ".env")
    config = json.loads((ROOT / args.config).read_text(encoding="utf-8"))
    retrievers = (
        build_retrievers(config, ROOT / args.corpus, needed=[args.scheme])
        if args.scheme != "A_direct"
        else {}
    )
    if args.scheme != "A_direct" and args.scheme not in retrievers:
        raise SystemExit(f"{args.scheme} 尚未就绪（成员 A 的检索器不可用）")
    client = None
    if not args.no_llm:
        client = LLMClient(config)

    if args.question:
        answer_question(args.question, config, retrievers, client, args.scheme, args.k or None, not args.no_llm)
        return
    print("输入问题后回车开始问答（输入 q 退出）")
    while True:
        try:
            question = input("\n问题> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if not question or question.lower() in {"q", "quit", "exit"}:
            break
        try:
            answer_question(question, config, retrievers, client, args.scheme, args.k or None, not args.no_llm)
        except Exception as exc:
            print(f"[error] {exc}")


if __name__ == "__main__":
    main()
