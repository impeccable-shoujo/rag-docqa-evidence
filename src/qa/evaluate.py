"""评测脚本：答案正确率（EM/F1）、无答案题正确拒答率、引用忠实度抽样核查表、
平均响应时间与 API 成本，输出 results/metrics.md / metrics.json / 图表 / 核查表 / 错例。

口径（与报告一致）：
- 答案正确率只在有答案题（is_impossible=False）上算，预测做 SQuAD 官方归一化（转小写、
  去标点、去冠词 a/an/the、压缩空白）后与参考答案比 Exact Match / token F1；拒答视为答错。
- 无答案题正确拒答率 = 无答案题中被统一拒答规则判为拒答的比例。
- 总正确率 =（有答案题 EM 命中数 + 无答案题正确拒答数）/ 总题数，对应 SQuAD 官方把
  “对无答案题输出无法回答”视为正确的口径。
- 有答案题误拒率 = 有答案题中被误判为拒答的比例。
"""

import argparse
import csv
import json
import random
import re
import statistics
import string
from pathlib import Path

from schema import QAResult, Question
from src.qa.prompts import is_refusal_answer

SCHEME_ORDER = ("A_direct", "B_bm25", "C_vector")
SCHEME_LABEL = {
    "A_direct": "A_direct（直接调用）",
    "B_bm25": "B_bm25（BM25）",
    "C_vector": "C_vector（向量）",
}


def normalize_answer(text):
    def remove_articles(s):
        return re.sub(r"\b(a|an|the)\b", " ", s)

    def white_space_fix(s):
        return " ".join(s.split())

    def remove_punc(s):
        exclude = set(string.punctuation)
        return "".join(ch for ch in s if ch not in exclude)

    return white_space_fix(remove_articles(remove_punc((text or "").lower())))


def token_f1(pred, gold):
    p = normalize_answer(pred).split()
    g = normalize_answer(gold).split()
    if not p and not g:
        return 1.0
    if not p or not g:
        return 0.0
    common = {}
    for t in p:
        common[t] = common.get(t, 0) + 1
    overlap = 0
    for t in g:
        if common.get(t, 0) > 0:
            overlap += 1
            common[t] -= 1
    if overlap == 0:
        return 0.0
    prec, rec = overlap / len(p), overlap / len(g)
    return 2 * prec * rec / (prec + rec)


def exact_match(pred, gold):
    return 1.0 if normalize_answer(pred) == normalize_answer(gold) else 0.0


def load_corpus(path):
    corpus = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if line.strip():
            item = json.loads(line)
            corpus[item["id"]] = item
    return corpus


def load_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def pct(x):
    return round(x * 100, 1)


def summarize(scheme, questions, results, traces, k):
    rows = [r for r in results if r.scheme == scheme]
    by_q = {r.question_id: r for r in rows}
    trace_by_q = {
        t["question_id"]: t for t in traces if t.get("scheme") == scheme
    }
    ans_q = [q for q in questions if not q.is_impossible and q.id in by_q]
    unans_q = [q for q in questions if q.is_impossible and q.id in by_q]

    ems, f1s, false_refusals = [], [], 0
    for q in ans_q:
        r = by_q[q.id]
        ems.append(exact_match(r.answer, q.answer))
        f1s.append(token_f1(r.answer, q.answer))
        false_refusals += int(r.is_refusal)

    correct_refusals = sum(int(by_q[q.id].is_refusal) for q in unans_q)
    n_ans, n_unans = len(ans_q), len(unans_q)
    total = n_ans + n_unans

    cites_total = cites_valid = 0
    answered_cited = answered_total = 0
    gold_cited = gold_total = 0
    refusal_with_citation = 0
    for q in ans_q:
        r = by_q[q.id]
        if r.is_refusal:
            refusal_with_citation += int(bool(r.cited_ids))
            continue
        answered_total += 1
        if r.cited_ids:
            answered_cited += 1
            cites_total += len(r.cited_ids)
            allowed = set((trace_by_q.get(q.id) or {}).get("retrieved_ids", []))
            cites_valid += sum(1 for c in r.cited_ids if c in allowed)
            gold_total += 1
            gold_cited += int(bool(set(r.cited_ids) & set(q.gold_ids)))
    for q in unans_q:
        r = by_q[q.id]
        if r.is_refusal:
            refusal_with_citation += int(bool(r.cited_ids))

    latencies = [r.latency_ms for r in rows]
    costs = [r.cost for r in rows]
    lat_sorted = sorted(latencies)
    p95 = lat_sorted[min(len(lat_sorted) - 1, int(round(0.95 * (len(lat_sorted) - 1))))] if lat_sorted else 0.0

    summary = {
        "scheme": scheme,
        "n": len(rows),
        "answerable_n": n_ans,
        "unanswerable_n": n_unans,
        "em": sum(ems) / n_ans if n_ans else 0.0,
        "f1": sum(f1s) / n_ans if n_ans else 0.0,
        "false_refusal_rate": false_refusals / n_ans if n_ans else 0.0,
        "correct_refusal_rate": correct_refusals / n_unans if n_unans else 0.0,
        "overall_accuracy": (sum(ems) + correct_refusals) / total if total else 0.0,
        "avg_latency_ms": statistics.mean(latencies) if latencies else 0.0,
        "p95_latency_ms": p95,
        "avg_prompt_tokens": statistics.mean(r.prompt_tokens for r in rows) if rows else 0.0,
        "avg_completion_tokens": statistics.mean(r.completion_tokens for r in rows) if rows else 0.0,
        "total_cost": sum(costs),
        "avg_cost": sum(costs) / len(rows) if rows else 0.0,
        "citation": {
            "answered_total": answered_total,
            "answered_with_citation": answered_cited,
            "citation_format_rate": answered_cited / answered_total if answered_total else 0.0,
            "cited_total": cites_total,
            "cited_in_retrieved_rate": cites_valid / cites_total if cites_total else 0.0,
            "evidence_hit_rate": gold_cited / gold_total if gold_total else 0.0,
            "gold_total": gold_total,
            "gold_cited": gold_cited,
            "refusal_with_citation": refusal_with_citation,
        },
    }
    return summary, by_q, trace_by_q


def load_human_review(csv_path):
    """读取上一次已填写的人工核查列，按 (question_id, scheme) 复用，避免重跑评测时被清空。"""
    if not csv_path.exists():
        return {}
    saved = {}
    try:
        with csv_path.open(encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                sup = (row.get("human_supported") or "").strip()
                note = (row.get("human_note") or "").strip()
                if sup or note:
                    saved[(row.get("question_id"), row.get("scheme"))] = (sup, note)
    except Exception:
        return {}
    return saved


def summarize_human_review(rows):
    """统计人工核查结果：是 / 部分 / 否 / 待填。"""
    counts = {"是": 0, "部分": 0, "否": 0, "待填": 0}
    for row in rows:
        key = (row.get("human_supported") or "").strip()
        counts[key if key in counts else "待填"] += 1
    judged = counts["是"] + counts["部分"] + counts["否"]
    return {
        "counts": counts,
        "judged": judged,
        "support_rate": (counts["是"] + counts["部分"]) / judged if judged else 0.0,
        "strict_rate": counts["是"] / judged if judged else 0.0,
    }


def build_citation_sheet(schemes_summary, questions, results, traces, corpus, size, seed):
    """从 B/C 作答成功的样本中抽取引用核查表，供人工逐条判断引用片段是否真的支持答案。"""
    random.seed(seed)
    by_key = {(r.question_id, r.scheme): r for r in results}
    trace_by_key = {(t["question_id"], t["scheme"]): t for t in traces}
    pool = [
        (q, s, by_key[(q.id, s)])
        for s in schemes_summary
        if s in ("B_bm25", "C_vector")
        for q in questions
        if (q.id, s) in by_key
        and not by_key[(q.id, s)].is_refusal
        and by_key[(q.id, s)].cited_ids
    ]
    if not pool:
        return []
    random.shuffle(pool)
    picked = pool[:size]
    rows = []
    for i, (q, s, r) in enumerate(picked, 1):
        snippet_parts = []
        for cid in r.cited_ids:
            text = (corpus.get(cid) or {}).get("text", "")
            snippet_parts.append(f"[{cid}] {text[:320]}")
        is_gold = bool(set(r.cited_ids) & set(q.gold_ids))
        rows.append(
            {
                "check_id": f"C{i:03d}",
                "scheme": s,
                "question_id": q.id,
                "answerable": "否" if q.is_impossible else "是",
                "question": q.question,
                "gold_answer": q.answer,
                "model_answer": r.answer,
                "cited_ids": " ".join(r.cited_ids),
                "gold_ids": " ".join(q.gold_ids),
                "auto_cited_is_gold": "是" if is_gold else "否",
                "cited_evidence_excerpt": " || ".join(snippet_parts),
                "human_supported": "",
                "human_note": "",
            }
        )
    return rows


def write_citation_sheet(rows, out_dir):
    csv_path = out_dir / "citation_check.csv"
    if not rows:
        csv_path.write_text("", encoding="utf-8")
        return csv_path
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    md = ["# 引用忠实度抽样核查表", ""]
    md.append(
        f"共抽取 {len(rows)} 条 B/C 作答（非拒答、带引用编号）样本，`auto_cited_is_gold` 为按 gold 片段编号的初筛结果，"
        "不能替代人工判断；人工核查口径是看 `cited_evidence_excerpt` 中片段原文是否真的支撑 `model_answer`，"
        "在 CSV 的 `human_supported` 列填「是 / 否 / 部分」并在 `human_note` 写理由。"
    )
    md.append("")
    hr = summarize_human_review(rows)
    c = hr["counts"]
    md.append(
        f"**人工核查汇总**：已判定 {hr['judged']} / {len(rows)} 条，其中支持（是）{c['是']} 条、部分支持 {c['部分']} 条、"
        f"不支持（否）{c['否']} 条、待填 {c['待填']} 条；支持率（是+部分）{hr['support_rate'] * 100:.1f}%，严格支持率（是）{hr['strict_rate'] * 100:.1f}%。"
    )
    md.append("")
    for row in rows:
        md.append(
            f"### {row['check_id']} · {row['scheme']} · {row['question_id']}（有答案题：{row['answerable']}）\n\n"
            f"- 问题：{row['question']}\n"
            f"- 参考答案：{row['gold_answer']}\n"
            f"- 模型答案：{row['model_answer']}\n"
            f"- 引用片段：{row['cited_ids']}（gold 片段：{row['gold_ids']}，初筛：{row['auto_cited_is_gold']}）\n"
            f"- 片段原文节选：{row['cited_evidence_excerpt']}\n"
            f"- 人工核查结论：{row['human_supported'] or '（待填写）'}\n"
            f"- 核查说明：{row['human_note'] or '（待填写）'}\n"
        )
    (out_dir / "citation_check.md").write_text("\n".join(md), encoding="utf-8")
    return csv_path


def build_error_cases(questions, results, traces, corpus):
    by_key = {(r.question_id, r.scheme): r for r in results}
    trace_by_key = {(t["question_id"], t["scheme"]): t for t in traces}
    schemes = [s for s in SCHEME_ORDER if any(r.scheme == s for r in results)]
    q_by_id = {q.id: q for q in questions}

    def case(q, s, reason):
        r = by_key[(q.id, s)]
        tr = trace_by_key.get((q.id, s), {})
        return {
            "question_id": q.id,
            "scheme": s,
            "reason": reason,
            "question": q.question,
            "gold": q.answer,
            "pred": r.answer,
            "refusal": r.is_refusal,
            "cited": " ".join(r.cited_ids),
            "gold_ids": " ".join(q.gold_ids),
            "retrieved": " ".join(tr.get("retrieved_ids", [])),
        }

    categories = {}
    # ① 检索漏召回：gold 片段没进 Top-K，且最终答错或被误拒
    leak = []
    for q in questions:
        if q.is_impossible:
            continue
        for s in ("B_bm25", "C_vector"):
            if (q.id, s) not in by_key:
                continue
            tr = trace_by_key.get((q.id, s), {})
            r = by_key[(q.id, s)]
            if not (set(tr.get("retrieved_ids", [])) & set(q.gold_ids)) and (
                r.is_refusal or exact_match(r.answer, q.answer) == 0
            ):
                leak.append(case(q, s, "gold 片段未进入 Top-K 且答案错误/误拒"))
    categories["① 检索漏召回"] = leak

    # ② 上下文噪声 / 误拒答与误答：检索到了 gold 仍然答错或拒答
    noise = []
    for q in questions:
        if q.is_impossible:
            continue
        for s in ("B_bm25", "C_vector"):
            if (q.id, s) not in by_key:
                continue
            tr = trace_by_key.get((q.id, s), {})
            r = by_key[(q.id, s)]
            if (set(tr.get("retrieved_ids", [])) & set(q.gold_ids)) and (
                r.is_refusal or exact_match(r.answer, q.answer) == 0
            ):
                noise.append(case(q, s, "gold 片段已在上下文中，仍未答对"))
    categories["② 上下文噪声 / 读错证据"] = noise

    # ③ 硬编答案：无答案题却被作答
    hard = []
    for q in questions:
        if not q.is_impossible:
            continue
        for s in schemes:
            if (q.id, s) in by_key and not by_key[(q.id, s)].is_refusal:
                hard.append(case(q, s, "无答案题未拒答"))
    categories["③ 硬编答案（无答案题未拒答）"] = hard

    # ④ 引用错指：带引用但没有任何一条引用是 gold 证据段
    wrong_cite = []
    for q in questions:
        if q.is_impossible:
            continue
        for s in ("B_bm25", "C_vector"):
            if (q.id, s) not in by_key:
                continue
            r = by_key[(q.id, s)]
            if r.cited_ids and not r.is_refusal and not (set(r.cited_ids) & set(q.gold_ids)):
                wrong_cite.append(case(q, s, "引用片段不含 gold 证据段"))
    categories["④ 引用错指"] = wrong_cite

    md = ["# 典型错例分析", ""]
    md.append("各类错例按方案自动汇总，每类最多展示 4 条代表样本（完整数据见 results.jsonl 与 trace.jsonl）。")
    md.append("")
    for name, items in categories.items():
        md.append(f"## {name}（共 {len(items)} 条）")
        md.append("")
        if not items:
            md.append("本类未发现样本。")
            md.append("")
            continue
        for it in items[:4]:
            md.append(
                f"- `{it['question_id']}` · {it['scheme']} · {it['reason']}\n"
                f"  - 问题：{it['question']}\n"
                f"  - 参考：{it['gold'] or '（无答案）'}｜预测：{it['pred']}（refusal={it['refusal']}，引用={it['cited'] or '无'}）\n"
                f"  - gold 片段：{it['gold_ids'] or '（空）'}｜检索返回：{it['retrieved']}"
            )
        md.append("")
    return "\n".join(md), {k: len(v) for k, v in categories.items()}


def make_figure(summaries, out_dir):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Noto Sans CJK SC", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    schemes = [s["scheme"] for s in summaries]
    labels = [SCHEME_LABEL.get(s, s) for s in schemes]
    metrics = [
        ("答案 EM", [pct(s["em"]) for s in summaries]),
        ("答案 F1", [pct(s["f1"]) for s in summaries]),
        ("无答案题正确拒答率", [pct(s["correct_refusal_rate"]) for s in summaries]),
        ("总正确率", [pct(s["overall_accuracy"]) for s in summaries]),
    ]

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.2), gridspec_kw={"width_ratios": [2.1, 1]})
    ax = axes[0]
    n = len(metrics)
    width = 0.8 / max(1, len(schemes))
    x = list(range(n))
    palette = ["#7f8c9b", "#2f6fb3", "#2a9d8f"]
    for i, s in enumerate(schemes):
        vals = [m[1][i] for m in metrics]
        ax.bar([xi + (i - (len(schemes) - 1) / 2) * width for xi in x], vals, width=width, label=labels[i], color=palette[i % len(palette)])
        for xi, v in zip(x, vals):
            ax.text(xi + (i - (len(schemes) - 1) / 2) * width, v + 1.2, f"{v:.1f}", ha="center", va="bottom", fontsize=8)
    ax.set_xticks(x)
    ax.set_xticklabels([m[0] for m in metrics], fontsize=9)
    ax.set_ylabel("百分比 (%)")
    ax.set_ylim(0, 125)
    ax.set_title("三方案主指标对比", fontsize=11)
    ax.legend(fontsize=8, frameon=False, loc="upper right", ncol=3, bbox_to_anchor=(1.0, 1.02))
    ax.grid(axis="y", alpha=0.3)
    ax.spines[["top", "right"]].set_visible(False)

    ax2 = axes[1]
    cite_schemes = [s for s in summaries if s["scheme"] != "A_direct"]
    if cite_schemes:
        names = [SCHEME_LABEL.get(s["scheme"], s["scheme"]) for s in cite_schemes]
        hit = [pct(s["citation"]["evidence_hit_rate"]) for s in cite_schemes]
        fmt_rate = [pct(s["citation"]["citation_format_rate"]) for s in cite_schemes]
        xx = list(range(len(cite_schemes)))
        ax2.bar([i - 0.18 for i in xx], fmt_rate, width=0.34, color="#b0b7bf", label="带引用作答比例")
        ax2.bar([i + 0.18 for i in xx], hit, width=0.34, color="#2f6fb3", label="引用命中证据段")
        for i in xx:
            ax2.text(i - 0.18, fmt_rate[i] + 1.2, f"{fmt_rate[i]:.1f}", ha="center", fontsize=8)
            ax2.text(i + 0.18, hit[i] + 1.2, f"{hit[i]:.1f}", ha="center", fontsize=8)
        ax2.set_xticks(xx)
        ax2.set_xticklabels(names, fontsize=8)
        ax2.set_ylim(0, 140)
        ax2.set_title("引用质量（B/C）", fontsize=11)
        ax2.legend(fontsize=8, frameon=False, loc="upper left", ncol=2, bbox_to_anchor=(0.0, 1.03))
        ax2.grid(axis="y", alpha=0.3)
        ax2.spines[["top", "right"]].set_visible(False)
    else:
        ax2.axis("off")

    fig.tight_layout()
    fig_dir = out_dir / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    png = fig_dir / "scheme_compare.png"
    fig.savefig(png, dpi=160)
    plt.close(fig)
    return png


def fmt_pct(x):
    return f"{pct(x):.1f}%"


def write_metrics_md(summaries, config, meta, error_counts, citation_rows, out_dir, corpus_size, question_count):
    lines = ["# 三方案评测结果", ""]
    lines.append("## 实验设置")
    lines.append("")
    lines.append(f"- 生成模型：`{config['model']}`（三方案共用，temperature={config['temperature']}，max_tokens={config['max_tokens']}，thinking=disabled）")
    lines.append(f"- 检索条数 K = {config['k']}，上下文长度上限 = {config['max_context_chars']} 字符")
    lines.append(f"- 题目数：{question_count}（语料片段数：{corpus_size}）；运行时间：{meta.get('finished_at', '-')}")
    lines.append(f"- 答案归一化：SQuAD 官方口径（小写、去标点、去冠词、压缩空白）；EM/F1 仅在 150 道有答案题上计算，拒答按答错计")
    lines.append("- 拒答判定：清洗后以「无法回答」开头，或整句等于常见拒答短语；拒答样本的引用编号不计入引用指标")
    lines.append("")
    lines.append("## 主指标")
    lines.append("")
    lines.append("| 方案 | 答案 EM | 答案 F1 | 有答案题误拒率 | 无答案题正确拒答率 | 总正确率 | 平均时延(ms) | 平均输入/输出 tokens | 总成本(CNY) | 单题成本(CNY) |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|")
    for s in summaries:
        lines.append(
            f"| {SCHEME_LABEL.get(s['scheme'], s['scheme'])} | {fmt_pct(s['em'])} | {fmt_pct(s['f1'])} | "
            f"{fmt_pct(s['false_refusal_rate'])} | {fmt_pct(s['correct_refusal_rate'])} | {fmt_pct(s['overall_accuracy'])} | "
            f"{s['avg_latency_ms']:.0f} | {s['avg_prompt_tokens']:.0f} / {s['avg_completion_tokens']:.0f} | "
            f"{s['total_cost']:.4f} | {s['avg_cost']:.6f} |"
        )
    lines.append("")
    lines.append("注：总正确率 =（有答案题 EM 命中数 + 无答案题正确拒答数）/ 总题数；有答案题误拒率越低越好。")
    lines.append("")
    lines.append("## 引用质量（仅 B/C 方案）")
    lines.append("")
    lines.append("| 方案 | 作答样本数 | 带引用的作答比例 | 引用编号落在检索片段内的比例 | 引用命中证据段比例 |")
    lines.append("|---|---|---|---|---|")
    for s in summaries:
        if s["scheme"] == "A_direct":
            continue
        c = s["citation"]
        lines.append(
            f"| {SCHEME_LABEL.get(s['scheme'], s['scheme'])} | {c['answered_total']} | {fmt_pct(c['citation_format_rate'])} | "
            f"{fmt_pct(c['cited_in_retrieved_rate'])} | {fmt_pct(c['evidence_hit_rate'])} |"
        )
    lines.append("")
    hr = summarize_human_review(citation_rows)
    hc = hr["counts"]
    human_line = (
        f"该指标只是自动初筛，人工核查表见 `results/citation_check.csv`（抽样 {len(citation_rows)} 条："
        f"人工判定支持 {hc['是']} 条、部分支持 {hc['部分']} 条、不支持 {hc['否']} 条、待填 {hc['待填']} 条，"
        f"支持率 {hr['support_rate'] * 100:.1f}%，严格支持率 {hr['strict_rate'] * 100:.1f}%）。"
        if hr["judged"]
        else f"该指标只是自动初筛，人工核查表见 `results/citation_check.csv`（抽样 {len(citation_rows)} 条，含待填的「是否支持」列）。"
    )
    lines.append(
        "口径：带引用作答比例 = 非拒答的有答案题中输出了至少一个 [Pxxx] 的比例；引用命中证据段比例 = 在带引用的作答中，至少有一条引用编号属于该题 gold 片段的比例；"
        + human_line
    )
    lines.append("")
    lines.append("## 结论摘要（自动生成，供报告撰写参考）")
    lines.append("")
    if len(summaries) >= 2:
        base = summaries[0]
        for s in summaries[1:]:
            de = (s["em"] - base["em"]) * 100
            df1 = (s["f1"] - base["f1"]) * 100
            dt = (s["avg_latency_ms"] - base["avg_latency_ms"])
            dc = (s["avg_cost"] - base["avg_cost"])
            lines.append(
                f"- {SCHEME_LABEL.get(s['scheme'], s['scheme'])} 相对 A_direct：EM {de:+.1f} 个百分点，F1 {df1:+.1f} 个百分点，"
                f"无答案题正确拒答率 {pct(s['correct_refusal_rate'] - base['correct_refusal_rate']):+.1f} 个百分点，"
                f"平均时延 {dt:+.0f} ms，单题成本 {dc:+.6f} CNY。"
            )
    if any(s["scheme"] == "B_bm25" for s in summaries) and any(s["scheme"] == "C_vector" for s in summaries):
        b = next(s for s in summaries if s["scheme"] == "B_bm25")
        c = next(s for s in summaries if s["scheme"] == "C_vector")
        lines.append(
            f"- BM25 与向量检索对比：EM 差 {(c['em'] - b['em']) * 100:+.1f} 个百分点，引用命中证据段比例差 "
            f"{(c['citation']['evidence_hit_rate'] - b['citation']['evidence_hit_rate']) * 100:+.1f} 个百分点。"
        )
    lines.append(
        "- 错例统计：" + "；".join(f"{k} {v} 条" for k, v in error_counts.items()) + "（详见 results/error_cases.md）。"
    )
    lines.append("")
    (out_dir / "metrics.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--questions", default="data/questions.json")
    parser.add_argument("--corpus", default="data/corpus.jsonl")
    parser.add_argument("--results", default="results/results.jsonl")
    parser.add_argument("--trace", default="results/trace.jsonl")
    parser.add_argument("--out-dir", default="results")
    args = parser.parse_args()

    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    questions = [Question(**q) for q in json.loads(Path(args.questions).read_text(encoding="utf-8"))]
    results = [QAResult(**r) for r in load_jsonl(args.results)]
    traces = load_jsonl(args.trace) if Path(args.trace).exists() else []
    corpus = load_corpus(args.corpus)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    meta_path = out_dir / "run_meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

    schemes = [s for s in SCHEME_ORDER if any(r.scheme == s for r in results)]
    summaries = []
    for scheme in schemes:
        summary, _, _ = summarize(scheme, questions, results, traces, int(config["k"]))
        summaries.append(summary)

    citation_rows = build_citation_sheet(
        schemes, questions, results, traces, corpus,
        int(config.get("citation_check_sample_size", 40)), int(config.get("seed", 42)),
    )
    saved = load_human_review(out_dir / "citation_check.csv")
    for row in citation_rows:
        pair = saved.get((row["question_id"], row["scheme"]))
        if pair:
            row["human_supported"], row["human_note"] = pair
    write_citation_sheet(citation_rows, out_dir)
    error_md, error_counts = build_error_cases(questions, results, traces, corpus)
    (out_dir / "error_cases.md").write_text(error_md, encoding="utf-8")
    png = make_figure(summaries, out_dir)
    write_metrics_md(
        summaries, config, meta, error_counts, citation_rows, out_dir,
        len(corpus), len({q.id for q in questions}),
    )
    payload = {
        "config": config,
        "run_meta": meta,
        "metrics": summaries,
        "error_counts": error_counts,
        "citation_check_rows": len(citation_rows),
        "figure": str(png),
    }
    (out_dir / "metrics.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"评测完成：{len(summaries)} 个方案，{len(results)} 条结果")
    for s in summaries:
        print(
            f"  {s['scheme']:<9} EM={s['em']*100:.1f}%  F1={s['f1']*100:.1f}%  "
            f"误拒率={s['false_refusal_rate']*100:.1f}%  正确拒答率={s['correct_refusal_rate']*100:.1f}%  "
            f"总正确率={s['overall_accuracy']*100:.1f}%  时延={s['avg_latency_ms']:.0f}ms  单题成本={s['avg_cost']:.6f}CNY"
        )
    print(f"输出：{out_dir / 'metrics.md'}、citation_check.csv/md、error_cases.md、figures/{png.name}、metrics.json")


if __name__ == "__main__":
    main()
