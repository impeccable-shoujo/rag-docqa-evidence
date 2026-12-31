"""离线验证 K 与上下文上限档位：Recall@K、保 K 段最小字符预算、噪声与 token 成本估算。"""

import json
import statistics
from pathlib import Path

from src.qa.prompts import DEFAULT_MAX_CHUNK_CHARS, format_context
from src.retrieval.bm25 import BM25Retriever, load_chunks
from src.retrieval.vector import VectorRetriever

KS = (3, 5, 8, 10)
BUDGETS = (6000, 9000, 12000)
RECOMMENDED_BUDGET = 9000
PRICE_INPUT_PER_M = 2.0


def main():
    chunks = load_chunks("data/corpus.jsonl")
    questions = json.loads(Path("data/questions.json").read_text(encoding="utf-8"))
    gold_map = json.loads(Path("data/gold_map.json").read_text(encoding="utf-8"))
    answerable = [q for q in questions if not q["is_impossible"]]
    retrievers = {"B_bm25": BM25Retriever(chunks), "C_vector": VectorRetriever(chunks)}
    top_by_scheme = {
        scheme: {q["id"]: retriever.retrieve(q["question"], max(KS)) for q in questions}
        for scheme, retriever in retrievers.items()
    }

    lines = ["# K 与上下文上限调档网格（检索侧离线验证）", ""]
    lines.append("① 语料 19029 段、题目 300 条（有答案 150 / 无答案 150）；Recall@K 仅统计有答案题，字符预算与保留率统计全部 300 条。")
    lines.append(f"② 上下文打包采用每段 ≤ {DEFAULT_MAX_CHUNK_CHARS} 字符截断 + 保证保留 K 段；`max_context_chars` 候选档位 {BUDGETS}；「最小预算」指仅按 800 字符上限截断、不触发预算二次截断时保证 K 段所需字符数。")
    lines.append("③ 成本按输入未命中单价 2 元 / 百万 token、约 4 字符 / token 估算；只比较相对增量，不含缓存命中折扣。")
    lines.append("")

    for scheme, top in top_by_scheme.items():
        lines.append(f"## {scheme}")
        lines.append("")
        lines.append(
            "| K | Recall@K | 平均噪声段 | 无二次截断最小预算(max) | 无二次截断预算(p95) | "
            "6000 保留率 | 9000 保留率 | 12000 保留率 | 9000 下平均字符 | 相对 K=5 增量成本(元/题) |"
        )
        lines.append("|---|---|---|---|---|---|---|---|---|---|")
        base_chars = None
        for k in KS:
            recall = sum(
                1 for q in answerable
                if set(gold_map[q["id"]]) & {h.chunk_id for h in top[q["id"]][:k]}
            ) / len(answerable)
            noise = statistics.mean(
                sum(1 for h in top[q["id"]][:k] if h.chunk_id not in gold_map[q["id"]])
                for q in answerable
            )
            needed = []
            for q in questions:
                cap = [
                    f"[{h.chunk_id}] {h.text.strip()}"[:DEFAULT_MAX_CHUNK_CHARS]
                    for h in top[q["id"]][:k]
                ]
                needed.append(sum(len(x) for x in cap) + len(cap) - 1)
            rates = {}
            used_at_rec = []
            for budget in BUDGETS:
                kept_counts = []
                for q in questions:
                    _, kept, _, _, u = format_context(top[q["id"]][:k], budget, guarantee_k=True)
                    kept_counts.append(len(kept) == k)
                    if budget == RECOMMENDED_BUDGET:
                        used_at_rec.append(u["used_chars"])
                rates[budget] = sum(kept_counts) / len(kept_counts)
            avg_chars = statistics.mean(used_at_rec)
            if k == 5:
                base_chars = avg_chars
            delta_cost = (avg_chars - base_chars) / 4 / 1_000_000 * PRICE_INPUT_PER_M if base_chars else 0.0
            lines.append(
                f"| {k} | {recall:.4f} | {noise:.2f} | {max(needed)} | {sorted(needed)[int(0.95 * len(needed))]} | "
                f"{rates[6000] * 100:.1f}% | {rates[9000] * 100:.1f}% | {rates[12000] * 100:.1f}% | "
                f"{avg_chars:.0f} | {delta_cost:+.6f} |"
            )
        lines.append("")

    lines.append("## 档位建议")
    lines.append("")
    lines.append("① 主实验推荐 `K=8, max_context_chars=9000`：Recall@8 相对 K=5 提升 BM25 +3.3 / 向量 +2.0 个百分点，9000 字符高于两路 Top-8 无二次截断所需最大预算（6407 / 6247），保证 100% 保留 K 段；噪声段增加约 3 条、单题成本增加约 0.001 元。")
    lines.append("② 对照档位 1 `K=5, max_context_chars=9000`：证据覆盖与旧档位相同，只修复旧打包在 4 条 BM25 样本上整段丢弃导致的 3–4 段问题，可单独观察打包改造的影响。")
    lines.append("③ 对照档位 2 `K=10, max_context_chars=9000`：取满 Recall@10（BM25 0.8533 / 向量 0.8733），9000 字符同样保证 100% 保留，但噪声段升至约 9 条、字符预算增加约 3300，用于检验召回增益是否抵得过噪声。")
    lines.append("④ 旧档位回归使用 `--k 5 --max-context-chars 6000 --context-packing legacy`，与旧版「按排名整段丢弃」逐字一致；三方案新档位必须同步使用同一组 K 与上限。")
    lines.append("")
    out = Path("results/k_budget_grid.md")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    print(out.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
