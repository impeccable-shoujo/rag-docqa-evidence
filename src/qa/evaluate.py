"""评测脚本（issue #5 改造版）：答案正确率（EM/F1）、无答案题正确拒答率、引用忠实度抽样核查表、
平均响应时间与 API 成本，输出 results/metrics.md / metrics.json / 图表 / 核查表 / 错例。

口径（与报告一致）：
- 答案正确率只在有答案题（is_impossible=False）上算，预测做 SQuAD 官方归一化（转小写、
  去标点、去冠词 a/an/the、压缩空白）后与参考答案比 Exact Match / token F1；拒答视为答错。
- 无答案题正确拒答率 = 无答案题中被统一拒答规则判为拒答的比例。
- 总正确率 =（有答案题 EM 命中数 + 无答案题正确拒答数）/ 总题数，对应 SQuAD 官方把
  “对无答案题输出无法回答”视为正确的口径。
- 有答案题误拒率 = 有答案题中被误判为拒答的比例。

issue #5 改造要点：
- 抽样模板与人工标注解耦：`citation_check_template.csv` 只含自动列（空人工列），
  `citation_check.csv` 是按主键合并保留人工列后的汇总；重跑评测不覆盖非空人工列，
  已标注但不在新抽样中的行原样保留（标注永不丢失）。
- 分层抽样：按 answerable ∈ {是, 否} × scheme ∈ {B_bm25, C_vector} 四层定额抽取；
  旧档位 `K=5/6000` 可用 `--sampling legacy` 精确复现原 40 条样本。
- 新增 `answer_verdict` 列（应否拒答，独立于 `human_supported` 的引文忠实度）：
  可作答 / 应拒答 / 强答但引文支持 / 空（待填）。
- 引用原文节选改为「命中句窗口」：以与问题、模型答案词重叠最高的句子为中心扩展出的句窗口，
  关键句用『』标出，核查表单独即可复核 `human_note`。
- 输出新旧档位对比（读 results/baseline_k5_6000 与 results/tier_* 的 metrics.json）。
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
from src.retrieval.citation_sampling import plan_stratified_sample
from src.retrieval.evidence_excerpt import extract_evidence_excerpt

SCHEME_ORDER = ("A_direct", "B_bm25", "C_vector")
SCHEME_LABEL = {
    "A_direct": "A_direct（直接调用）",
    "B_bm25": "B_bm25（BM25）",
    "C_vector": "C_vector（向量）",
}

# 核查表列顺序（CSV 表头）
CHECK_FIELDS = [
    "check_id",
    "scheme",
    "question_id",
    "answerable",
    "tier",
    "question",
    "gold_answer",
    "model_answer",
    "cited_ids",
    "gold_ids",
    "auto_cited_is_gold",
    "cited_evidence_excerpt",
    "evidence_sentence",
    "human_supported",
    "human_note",
    "answer_verdict",
]
HUMAN_COLS = ("human_supported", "human_note", "answer_verdict")
# answer_verdict 取值（共享契约 docs/引用核查契约.md §3：应否拒答独立判定，与引文忠实度分开报告、不重复计分）
ANSWER_VERDICT_VALUES = ("可作答", "应拒答", "强答但引文支持", "正确拒答")
# 分层抽样四层（共享契约 §2：88 条 = 四层各 22 条；旧档位 37 个独立题目优先保留，seed=42）
STRATA_ORDER = (("是", "B_bm25"), ("是", "C_vector"), ("否", "B_bm25"), ("否", "C_vector"))
DEFAULT_PER_TIER = 22
DEFAULT_STRATA_QUOTA = {
    "是|B_bm25": DEFAULT_PER_TIER,
    "是|C_vector": DEFAULT_PER_TIER,
    "否|B_bm25": DEFAULT_PER_TIER,
    "否|C_vector": DEFAULT_PER_TIER,
}
DEFAULT_STRATA_SIZE = sum(DEFAULT_STRATA_QUOTA.values())
LEGACY_IDS_FILES = ("results/citation_check_k5_6000.csv", "results/baseline_k5_6000/citation_check.csv")


def is_new_packing(meta):
    """新打包（按段截断 + 保 K 段）在 run_meta.context_packing 中可能记为 truncate 或 truncate_per_chunk_keep_all。"""
    return (meta or {}).get("context_packing") in ("truncate", "truncate_per_chunk_keep_all")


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


# ---------------------------------------------------------------------------
# 证据句窗口（issue #5：让核查表单独即可复核 human_note）
# ---------------------------------------------------------------------------

_SENT_SPLIT = re.compile(r"(?<=[.!?。！？])\s+")
_WORD_RE = re.compile(r"[A-Za-z0-9]+")


def _tokens(text):
    return set(_WORD_RE.findall((text or "").lower()))


def evidence_window(text, question="", answer="", max_chars=760):
    """从句窗口中选与模型答案/问题词重叠最高的句子作为关键句，向前后扩展成 ≤ max_chars 的窗口。

    关键句用『』包住，窗口在原文首尾被截断时以 … 开头/结尾。
    """
    if not text:
        return ""
    flat = " ".join(text.split())
    sents = [s.strip() for s in _SENT_SPLIT.split(flat) if s.strip()]
    if not sents:
        return flat[:max_chars]
    qa = _tokens(question) | _tokens(answer)
    best, best_score = 0, -1.0
    for i, s in enumerate(sents):
        toks = _tokens(s)
        if not toks or not qa:
            score = 0.0
        else:
            overlap = len(toks & qa)
            score = overlap / (len(toks) ** 0.5 + 4.0)  # 兼顾覆盖率与句子信息密度
        if i == 0:
            score *= 1.03  # 首句常为主题句，轻微加权
        if score > best_score:
            best, best_score = i, score
    key_len = len(sents[best]) + 2
    if key_len > max_chars:  # 关键句本身超长：在关键句内截取包含答案词的位置
        seg = sents[best]
        ans_toks = sorted(_tokens(answer), key=len, reverse=True)
        pos = -1
        low = seg.lower()
        for t in ans_toks:
            if len(t) > 2 and t in low:
                pos = low.find(t)
                break
        start = 0 if pos < 0 else max(0, min(len(seg) - max_chars + 2, pos - max_chars // 3))
        cut = seg[start : start + max_chars - 2]
        return ("…" if start > 0 else "") + "『" + cut + "』" + ("…" if start + len(cut) < len(seg) else "")
    lo = hi = best
    used = key_len
    while True:
        expanded = False
        if hi + 1 < len(sents) and used + len(sents[hi + 1]) + 1 <= max_chars:
            hi += 1
            used += len(sents[hi]) + 1
            expanded = True
        if lo - 1 >= 0 and used + len(sents[lo - 1]) + 1 <= max_chars:
            lo -= 1
            used += len(sents[lo]) + 1
            expanded = True
        if not expanded:
            break
    parts = [f"『{sents[i]}』" if i == best else sents[i] for i in range(lo, hi + 1)]
    snippet = " ".join(parts)
    if lo > 0:
        snippet = "…" + snippet
    if hi < len(sents) - 1:
        snippet = snippet + "…"
    return snippet


def _try_a_extract(chunk_id, text, question, answer, cited_ids, corpus, max_chars):
    """若成员 A 已交付 src/retrieval/evidence_excerpt.py，优先调用其句窗口逻辑（兼容多种签名）。"""
    try:
        from src.retrieval import evidence_excerpt as mod  # type: ignore
    except Exception:
        return None
    for fname in ("extract_evidence_window", "evidence_window", "extract_window"):
        fn = getattr(mod, fname, None)
        if not callable(fn):
            continue
        attempts = (
            ((), dict(chunk_id=chunk_id, text=text, question=question, model_answer=answer, max_chars=max_chars)),
            ((), dict(chunk_id=chunk_id, question=question, answer=answer, cited_ids=cited_ids, max_chars=max_chars)),
            ((), dict(chunk_id=chunk_id, question=question, model_answer=answer, cited_ids=cited_ids, corpus=corpus)),
            ((text, question, answer), dict(max_chars=max_chars)),
        )
        for args, kwargs in attempts:
            try:
                out = fn(*args, **kwargs)
            except Exception:
                continue
            if isinstance(out, dict):
                out = out.get("text") or out.get("excerpt") or out.get("window")
            if isinstance(out, str) and out.strip():
                return " ".join(out.split())
    return None


def extract_excerpt(chunk_id, text, question, answer, cited_ids, corpus, max_chars=760):
    hit = _try_a_extract(chunk_id, text, question, answer, cited_ids, corpus, max_chars)
    if hit:
        return hit
    return evidence_window(text, question, answer, max_chars=max_chars)


# ---------------------------------------------------------------------------
# 指标汇总
# ---------------------------------------------------------------------------


def recall_at_k(questions, trace_by_q, k):
    """有答案题的 gold 证据段是否进入检索结果前 k 条（按 trace 的 retrieved_ids 计算）。"""
    ans = [q for q in questions if not q.is_impossible and q.id in trace_by_q]
    if not ans:
        return None
    hit = 0
    for q in ans:
        got = set((trace_by_q[q.id].get("retrieved_ids") or [])[:k])
        hit += int(bool(got & set(q.gold_ids)))
    return hit / len(ans)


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
            tr = trace_by_q.get(q.id) or {}
            # 引用合法性以实际进入上下文的片段为准（含内容审核兜底时的顺位补位片段）
            allowed = set(tr.get("context_ids") or tr.get("retrieved_ids") or [])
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
        "k": k,
        "recall_at_k": None if scheme == "A_direct" else recall_at_k(questions, trace_by_q, k),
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


def summarize_packing(traces, k):
    """上下文打包统计：B/C 方案中 len(context_ids) == K 的比例、截断率、丢弃率与字符占用。"""
    rows = [t for t in traces if t.get("scheme") in ("B_bm25", "C_vector")]
    if not rows:
        return None
    full_k = sum(1 for t in rows if len(t.get("context_ids") or []) == k)
    dropped = sum(len(t.get("dropped_ids") or []) for t in rows)
    truncated = sum(len(t.get("truncated_ids") or []) for t in rows)
    total_chunks = sum(len(t.get("context_ids") or []) for t in rows)
    used = [t.get("used_context_chars") for t in rows if t.get("used_context_chars") is not None]
    if not used:  # 旧 trace 没有 used_context_chars：用每段字符数之和近似
        for t in rows:
            chars = t.get("context_chars")
            if chars:
                used.append(sum(chars.values()))
    return {
        "n": len(rows),
        "k": k,
        "full_k_rate": full_k / len(rows),
        "dropped_chunks": dropped,
        "truncated_chunks": truncated,
        "truncated_rate": truncated / total_chunks if total_chunks else 0.0,
        "avg_used_context_chars": statistics.mean(used) if used else None,
        "max_used_context_chars": max(used) if used else None,
        "budget_exceeded_rows": sum(1 for t in rows if t.get("context_budget_exceeded")),
        "per_chunk_chars": rows[0].get("per_chunk_chars"),
        "max_context_chars": rows[0].get("max_context_chars"),
    }


# ---------------------------------------------------------------------------
# 人工核查：读取 / 合并 / 汇总 / 抽样
# ---------------------------------------------------------------------------


def load_annotations(paths):
    """读取已填写的人工核查列，按 (question_id, scheme) 索引；只记非空值，不覆盖已有非空值。

    返回 { (question_id, scheme): {"check_id":..., "human_supported":..., "human_note":...,
             "answer_verdict":..., "_has_human": bool, "_old_row": {...}} }
    """
    saved = {}
    for path in paths:
        path = Path(path)
        if not path.exists():
            continue
        try:
            with path.open(encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    qid = (row.get("question_id") or "").strip()
                    scheme = (row.get("scheme") or "").strip()
                    if not qid or not scheme:
                        continue
                    key = (qid, scheme)
                    entry = saved.setdefault(key, {"check_id": (row.get("check_id") or "").strip()})
                    if not entry["check_id"] and (row.get("check_id") or "").strip():
                        entry["check_id"] = row["check_id"].strip()
                    has_human = False
                    for col in HUMAN_COLS:
                        v = (row.get(col) or "").strip()
                        if v:
                            entry[col] = v
                            has_human = True
                    if has_human:
                        entry["_has_human"] = True
                        entry["_old_row"] = {k: (row.get(k) or "") for k in CHECK_FIELDS}
        except Exception:
            continue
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


def summarize_verdict(rows):
    """answer_verdict 独立统计（应否拒答），与 human_supported（引文忠实度）分开报告。"""
    counts = {v: 0 for v in ANSWER_VERDICT_VALUES}
    pending = 0
    for row in rows:
        v = (row.get("answer_verdict") or "").strip()
        if v in counts:
            counts[v] += 1
        else:
            pending += 1
    judged = len(rows) - pending
    return {
        "counts": counts,
        "pending": pending,
        "judged": judged,
        "answerable_rate": counts["可作答"] / judged if judged else 0.0,
        "should_refuse_rate": counts["应拒答"] / judged if judged else 0.0,
        "defensible_forced_answer_rate": counts["强答但引文支持"] / judged if judged else 0.0,
        "correct_refusal": counts["正确拒答"],
    }


def _sampling_pool(questions, results, schemes):
    by_key = {(r.question_id, r.scheme): r for r in results}
    pool = []
    for s in schemes:
        if s not in ("B_bm25", "C_vector"):
            continue
        for q in questions:
            r = by_key.get((q.id, s))
            if r is not None and not r.is_refusal and r.cited_ids:
                pool.append((q, s, r))
    return pool


def _sample_legacy(questions, results, schemes, size, seed):
    """旧档位抽样：全池 shuffle 后取前 size 条（用于 K=5/6000 基线 40 条的精确复现）。"""
    pool = _sampling_pool(questions, results, schemes)
    if not pool:
        return []
    random.seed(seed)
    random.shuffle(pool)
    return pool[:size]


def load_legacy_question_ids(paths=None):
    """旧档位 K=5/6000 核查表的独立 question_id 集合（共享契约 §2：37 个旧题在新抽样中优先保留）。"""
    qids = []
    for path in (paths or LEGACY_IDS_FILES):
        path = Path(path)
        if not path.exists():
            continue
        try:
            with path.open(encoding="utf-8-sig", newline="") as f:
                for row in csv.DictReader(f):
                    qid = (row.get("question_id") or "").strip()
                    if qid and qid not in qids:
                        qids.append(qid)
        except Exception:
            continue
        if qids:
            break
    return qids


def _sample_stratified(questions, results, schemes, size, seed, per_tier=None, legacy_qids=None):
    """共享契约 §2 四层定额抽样：22×4=88 条，旧题优先保留，seed=42，层内稳定排序。"""
    per_tier = int(per_tier) if per_tier else max(1, int(size) // len(STRATA_ORDER))
    legacy_qids = list(legacy_qids or [])
    rows = []
    for q, s, r in _sampling_pool(questions, results, schemes):
        rows.append(
            {
                "question_id": q.id,
                "scheme": s,
                "answerable": "否" if q.is_impossible else "是",
                "_q": q,
                "_s": s,
                "_r": r,
            }
        )
    selected = plan_stratified_sample(rows, legacy_qids, per_tier=per_tier, seed=seed)
    tier_order = {f"{label}_{scheme}": i for i, (label, scheme) in enumerate(STRATA_ORDER)}
    selected = sorted(
        selected,
        key=lambda row: (tier_order.get(f"{row['answerable']}_{row['scheme']}", 99), row["question_id"], row["scheme"]),
    )
    return [(row["_q"], row["_s"], row["_r"]) for row in selected]


def _next_free_check_id(taken, num):
    while True:
        cid = f"C{num:03d}"
        if cid not in taken:
            return cid, num + 1
        num += 1


def _build_row(check_id, q, s, r, corpus, excerpt_chars=760):
    parts = []
    for cid in r.cited_ids:
        text = (corpus.get(cid) or {}).get("text", "")
        excerpt = extract_excerpt(cid, text, q.question, r.answer, r.cited_ids, corpus, excerpt_chars)
        parts.append(f"[{cid}] {excerpt}")
    is_gold = bool(set(r.cited_ids) & set(q.gold_ids))
    tier = f"{'否' if q.is_impossible else '是'}_{s}"
    # 共享契约 §4：evidence_sentence 用成员 A 的 evidence_excerpt.extract_evidence_excerpt 生成
    if r.cited_ids:
        evidence_sentence = extract_evidence_excerpt(
            r.cited_ids[0], r.answer, cited_ids=r.cited_ids, corpus=corpus, max_chars=excerpt_chars
        )
    else:
        evidence_sentence = ""
    return {
        "check_id": check_id,
        "scheme": s,
        "question_id": q.id,
        "answerable": "否" if q.is_impossible else "是",
        "tier": tier,
        "question": q.question,
        "gold_answer": q.answer,
        "model_answer": r.answer,
        "cited_ids": " ".join(r.cited_ids),
        "gold_ids": " ".join(q.gold_ids),
        "auto_cited_is_gold": "是" if is_gold else "否",
        "cited_evidence_excerpt": " || ".join(parts),
        "evidence_sentence": evidence_sentence,
        "human_supported": "",
        "human_note": "",
        "answer_verdict": "",
    }


def build_citation_sheet(
    schemes,
    questions,
    results,
    traces,
    corpus,
    size,
    seed,
    sampling="stratified",
    quota=None,
    saved=None,
    per_tier=None,
    legacy_qids=None,
):
    """生成核查表行：新抽样 + 合并已有人工列；已标注但不在新抽样内的行原样保留。"""
    saved = saved or {}
    if sampling == "legacy":
        picked = _sample_legacy(questions, results, schemes, size, seed)
    else:
        picked = _sample_stratified(
            questions, results, schemes, size, seed, per_tier=per_tier, legacy_qids=legacy_qids
        )

    taken = {
        e["check_id"]
        for e in saved.values()
        if e.get("_has_human") and e.get("check_id")
    }
    cursor = 1
    rows, used_keys = [], set()
    for idx, (q, s, r) in enumerate(picked, 1):
        key = (q.id, s)
        entry = saved.get(key) or {}
        if sampling == "legacy":
            cid = entry.get("check_id") if entry.get("_has_human") and entry.get("check_id") else None
            if not cid:
                cid, cursor = _next_free_check_id(taken, cursor)
                taken.add(cid)
        else:
            # 共享契约 §2：新样本按层稳定排序后依次编号 C001…C088（重跑幂等）
            cid = f"C{idx:03d}"
            if cid in taken:
                taken.discard(cid)
        row = _build_row(cid, q, s, r, corpus)
        for col in HUMAN_COLS:
            if entry.get(col):
                row[col] = entry[col]
        rows.append(row)
        used_keys.add(key)

    # 已标注但不在本次抽样中的行：原样保留（人工标注永不因抽样/参数变化而丢失）
    for key, entry in saved.items():
        if key in used_keys or not entry.get("_has_human"):
            continue
        old = entry.get("_old_row") or {}
        if not old.get("question_id"):
            continue
        extra = {col: old.get(col, "") for col in CHECK_FIELDS}
        for col in HUMAN_COLS:
            if entry.get(col):
                extra[col] = entry[col]
        rows.append(extra)

    rows.sort(key=lambda x: x["check_id"])
    return rows


def write_citation_sheet(rows, out_dir, sampling_info=None):
    out_dir = Path(out_dir)
    template_path = out_dir / "citation_check_template.csv"
    csv_path = out_dir / "citation_check.csv"
    if not rows:
        template_path.write_text("", encoding="utf-8")
        csv_path.write_text("", encoding="utf-8")
        (out_dir / "citation_check.md").write_text("# 引用忠实度抽样核查表\n\n本次未生成核查样本。\n", encoding="utf-8")
        return csv_path

    with template_path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CHECK_FIELDS)
        w.writeheader()
        for row in rows:
            w.writerow({**row, **{c: "" for c in HUMAN_COLS}})
    with csv_path.open("w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=CHECK_FIELDS)
        w.writeheader()
        w.writerows(rows)

    md = ["# 引用忠实度抽样核查表", ""]
    if sampling_info:
        md.append(
            f"抽样规格：{sampling_info.get('sampling')}，目标 {sampling_info.get('size')} 条"
            f"（按共享契约 `docs/引用核查契约.md` 四层定额：{sampling_info.get('quota_text')}），seed={sampling_info.get('seed')}；"
            f"统计单位为「作答样本」（一条非拒答且带引用的 B/C 作答），主键 `(check_id, question_id, scheme)`。"
        )
        md.append("")
    md.append(
        "两列判定严格分离：`human_supported`（是 / 部分 / 否）只判断**所引片段原文是否支撑模型答案**；"
        "`answer_verdict`（可作答 / 应拒答 / 强答但引文支持 / 正确拒答）判断**这道题应不应该作答**，两者不重复计分。"
        "`cited_evidence_excerpt` 为命中句窗口（关键句用『』标出，… 表示窗口在原文中还有上下文），"
        "`evidence_sentence` 为成员 A `extract_evidence_excerpt` 生成的证据句窗口（` || ` 连接多段）；"
        "`tier` 标注所属分层（如 `是_B_bm25`），核查表单独即可复核 `human_note`。"
    )
    md.append("")
    hr = summarize_human_review(rows)
    c = hr["counts"]
    md.append(
        f"**人工核查汇总（引文忠实度）**：已判定 {hr['judged']} / {len(rows)} 条，其中支持（是）{c['是']} 条、部分支持 {c['部分']} 条、"
        f"不支持（否）{c['否']} 条、待填 {c['待填']} 条；支持率（是+部分）{hr['support_rate'] * 100:.1f}%，严格支持率（是）{hr['strict_rate'] * 100:.1f}%。"
    )
    vr = summarize_verdict(rows)
    vc = vr["counts"]
    md.append("")
    md.append(
        f"**人工核查汇总（应否拒答）**：可作答 {vc['可作答']} 条、应拒答 {vc['应拒答']} 条、"
        f"强答但引文支持 {vc['强答但引文支持']} 条、正确拒答 {vc['正确拒答']} 条、待填 {vr['pending']} 条。"
    )
    md.append("")
    for row in rows:
        md.append(
            f"### {row['check_id']} · {row['scheme']} · {row['question_id']}（有答案题：{row['answerable']}，分层：{row.get('tier', '')}）\n\n"
            f"- 问题：{row['question']}\n"
            f"- 参考答案：{row['gold_answer'] or '（无答案）'}\n"
            f"- 模型答案：{row['model_answer']}\n"
            f"- 引用片段：{row['cited_ids']}（gold 片段：{row['gold_ids'] or '（空）'}，初筛：{row['auto_cited_is_gold']}）\n"
            f"- 命中句窗口：{row['cited_evidence_excerpt']}\n"
            f"- 证据句窗口（契约 evidence_sentence）：{row.get('evidence_sentence', '')}\n"
            f"- 引文是否支撑答案（human_supported）：{row['human_supported'] or '（待填写）'}\n"
            f"- 应否拒答（answer_verdict）：{row['answer_verdict'] or '（待填写）'}\n"
            f"- 核查说明（human_note）：{row['human_note'] or '（待填写）'}\n"
        )
    (out_dir / "citation_check.md").write_text("\n".join(md), encoding="utf-8")
    return csv_path


# ---------------------------------------------------------------------------
# 错例 / 图表 / 报告
# ---------------------------------------------------------------------------


def build_error_cases(questions, results, traces, corpus):
    by_key = {(r.question_id, r.scheme): r for r in results}
    trace_by_key = {(t["question_id"], t["scheme"]): t for t in traces}
    schemes = [s for s in SCHEME_ORDER if any(r.scheme == s for r in results)]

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

    hard = []
    for q in questions:
        if not q.is_impossible:
            continue
        for s in schemes:
            if (q.id, s) in by_key and not by_key[(q.id, s)].is_refusal:
                hard.append(case(q, s, "无答案题未拒答"))
    categories["③ 硬编答案（无答案题未拒答）"] = hard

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
    fig_dir = Path(out_dir) / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    png = fig_dir / "scheme_compare.png"
    fig.savefig(png, dpi=160)
    plt.close(fig)
    return png


def make_tier_figure(tiers, out_dir):
    """跨档位对比图：左=各档位三方案 EM，右=各档位三方案总正确率。"""
    if not tiers:
        return None
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Noto Sans CJK SC", "DejaVu Sans"]
    plt.rcParams["axes.unicode_minus"] = False

    labels = [t["label"] for t in tiers]
    schemes = list(SCHEME_ORDER)
    palette = {"A_direct": "#7f8c9b", "B_bm25": "#2f6fb3", "C_vector": "#2a9d8f"}
    x = list(range(len(tiers)))
    width = 0.8 / len(schemes)
    fig, axes = plt.subplots(1, 2, figsize=(12.5, 4.2))
    for ax, key, title in (
        (axes[0], "em", "答案 EM（有答案题）"),
        (axes[1], "overall_accuracy", "总正确率"),
    ):
        for i, s in enumerate(schemes):
            vals = []
            for t in tiers:
                m = next((m for m in t.get("metrics", []) if m.get("scheme") == s), None)
                vals.append(pct(m[key]) if m and m.get(key) is not None else 0.0)
            ax.bar([xi + (i - (len(schemes) - 1) / 2) * width for xi in x], vals, width=width * 0.92,
                   label=SCHEME_LABEL.get(s, s), color=palette[s])
            for xi, v in zip(x, vals):
                ax.text(xi + (i - (len(schemes) - 1) / 2) * width, v + 1.0, f"{v:.1f}", ha="center", fontsize=7)
        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=8, rotation=12)
        ax.set_ylim(0, 118)
        ax.set_ylabel("百分比 (%)")
        ax.set_title(title, fontsize=11)
        ax.grid(axis="y", alpha=0.3)
        ax.spines[["top", "right"]].set_visible(False)
    axes[1].legend(fontsize=8, frameon=False, loc="upper left", ncol=3)
    fig.tight_layout()
    fig_dir = Path(out_dir) / "figures"
    fig_dir.mkdir(parents=True, exist_ok=True)
    png = fig_dir / "tier_compare.png"
    fig.savefig(png, dpi=160)
    plt.close(fig)
    return png


def fmt_pct(x):
    return f"{pct(x):.1f}%"


def _tier_table(lines, tiers):
    if not tiers:
        return
    lines.append("## 新旧档位对比（同一模型 / 温度 / Prompt 骨架 / 题目集合，K 与上下文上限同步调整）")
    lines.append("")
    lines.append("| 档位 | 方案 | 实际 K | 上下文上限 | Recall@K | 答案 EM | 答案 F1 | 正确拒答率 | 误拒率 | 总正确率 | 平均输入 tokens | 单题成本(CNY) | 平均时延(ms) |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for t in tiers:
        conf = t.get("config", {}) or {}
        k_val = conf.get("k", "")
        ctx_val = conf.get("max_context_chars", "")
        for s in t.get("metrics", []):
            rec = s.get("recall_at_k")
            rec_txt = "—" if rec is None else f"{rec * 100:.1f}%"
            lines.append(
                f"| {t['label']} | {s.get('scheme')} | {k_val} | {ctx_val} | {rec_txt} | {fmt_pct(s.get('em', 0))} | "
                f"{fmt_pct(s.get('f1', 0))} | {fmt_pct(s.get('correct_refusal_rate', 0))} | {fmt_pct(s.get('false_refusal_rate', 0))} | "
                f"{fmt_pct(s.get('overall_accuracy', 0))} | {s.get('avg_prompt_tokens', 0):.0f} | {s.get('avg_cost', 0):.6f} | {s.get('avg_latency_ms', 0):.0f} |"
            )
    lines.append("")


def write_metrics_md(
    summaries,
    config,
    meta,
    error_counts,
    citation_rows,
    out_dir,
    corpus_size,
    question_count,
    packing=None,
    tiers=None,
):
    lines = ["# 三方案评测结果", ""]
    lines.append("## 实验设置")
    lines.append("")
    lines.append(f"- 生成模型：`{config['model']}`（三方案共用，temperature={config['temperature']}，max_tokens={config['max_tokens']}，thinking=disabled）")
    if is_new_packing(meta):
        packing_text = (
            f"检索条数 K = {config['k']}，上下文长度上限 = {config['max_context_chars']} 字符，"
            f"每段截断上限 = {config.get('max_chunk_chars', config.get('per_chunk_chars', 800))} 字符（按段截断 + 保证保留 K 段）"
        )
    else:
        packing_text = (
            f"检索条数 K = {config['k']}，上下文长度上限 = {config['max_context_chars']} 字符"
            "（旧档位打包方式：按排名整段丢弃放不下的片段）"
        )
    lines.append(f"- {packing_text}")
    lines.append(f"- 题目数：{question_count}（语料片段数：{corpus_size}）；运行时间：{meta.get('finished_at', '-')}")
    if packing:
        avg_ctx = (
            f"{packing['avg_used_context_chars']:.0f} 字符"
            if packing.get("avg_used_context_chars") is not None
            else "未记录（旧 trace 无字符统计）"
        )
        lines.append(
            f"- 打包校验（B/C 共 {packing['n']} 条）：`len(context_ids) == K` 比例 {packing['full_k_rate'] * 100:.1f}%，"
            f"被截断片段 {packing['truncated_chunks']} 段（截断率 {packing['truncated_rate'] * 100:.1f}%），"
            f"被整段丢弃 {packing['dropped_chunks']} 段，平均上下文 {avg_ctx}"
            + (f"，超预算行 {packing['budget_exceeded_rows']} 条" if packing.get("budget_exceeded_rows") else "")
        )
    lines.append("- 答案归一化：SQuAD 官方口径（小写、去标点、去冠词、压缩空白）；EM/F1 仅在 150 道有答案题上计算，拒答按答错计")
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
    if citation_rows:
        hr = summarize_human_review(citation_rows)
        hc = hr["counts"]
        vr = summarize_verdict(citation_rows)
        vc = vr["counts"]
        lines.append(
            f"**人工核查（引文忠实度，`human_supported`）**：抽样 {len(citation_rows)} 条，已判定 {hr['judged']} 条："
            f"支持 {hc['是']} 条、部分支持 {hc['部分']} 条、不支持 {hc['否']} 条、待填 {hc['待填']} 条；"
            f"支持率 {hr['support_rate'] * 100:.1f}%，严格支持率 {hr['strict_rate'] * 100:.1f}%（明细见 `citation_check.csv` / `citation_check.md`）。"
        )
        lines.append("")
        lines.append(
            f"**人工核查（应否拒答，`answer_verdict`，独立统计、与引文忠实度分开报告、不重复计分）**："
            f"可作答 {vc['可作答']} 条、应拒答 {vc['应拒答']} 条、强答但引文支持 {vc['强答但引文支持']} 条、"
            f"正确拒答 {vc['正确拒答']} 条、待填 {vr['pending']} 条。"
        )
        lines.append("")
    lines.append(
        "口径：带引用作答比例 = 非拒答的有答案题中输出了至少一个 [Pxxx] 的比例；引用命中证据段比例 = 在带引用的作答中，至少有一条引用编号属于该题 gold 片段的比例；该指标只是自动初筛，最终以人工核查为准。"
    )
    lines.append("")
    _tier_table(lines, tiers)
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
    (Path(out_dir) / "metrics.md").write_text("\n".join(lines), encoding="utf-8")


# ---------------------------------------------------------------------------
# 档位信息收集
# ---------------------------------------------------------------------------


def tier_display_label(name, k, ctx, packing):
    prefix = "旧档位" if name.startswith("baseline") else ("对照" if name.startswith("tier_") else "主档位")
    mode = "按段截断" if packing in ("truncate", "truncate_per_chunk_keep_all") else "整段丢弃"
    return f"{prefix} K={k}/{ctx}（{mode}）"


def collect_tiers(out_dir, current_summaries, tier_config, meta):
    """读取 baseline 与 tier_* 目录的 metrics.json，加上当前档位，拼成对比表数据。"""
    tiers = []
    seen = set()
    base_dir = Path(tier_config.get("baseline_results_dir", "results/baseline_k5_6000"))
    candidates = [base_dir] + sorted(Path("results").glob("tier_*")) if Path("results").exists() else [base_dir]
    for d in candidates:
        if not d.exists():
            continue
        rp = d.resolve()
        if rp in seen or rp == Path(out_dir).resolve():
            continue
        mp = d / "metrics.json"
        if not mp.exists():
            continue
        try:
            payload = json.loads(mp.read_text(encoding="utf-8"))
        except Exception:
            continue
        conf = payload.get("config", {}) or {}
        pack = (payload.get("run_meta", {}) or {}).get("context_packing")
        k_val = conf.get("k")
        ctx_val = conf.get("max_context_chars")
        tiers.append(
            {
                "label": tier_display_label(d.name, k_val, ctx_val, pack),
                "dir": str(d),
                "config": {"k": k_val, "max_context_chars": ctx_val, "per_chunk_chars": conf.get("per_chunk_chars")},
                "metrics": payload.get("metrics", []),
            }
        )
        seen.add(rp)
    tiers.append(
        {
            "label": tier_display_label(
                "main" if Path(out_dir).name in ("results", "") else Path(out_dir).name,
                tier_config["k"], tier_config["max_context_chars"], meta.get("context_packing"),
            ),
            "dir": str(out_dir),
            "config": {"k": tier_config["k"], "max_context_chars": tier_config["max_context_chars"], "per_chunk_chars": tier_config.get("per_chunk_chars")},
            "metrics": current_summaries,
        }
    )
    return tiers


def effective_tier_config(config, meta):
    """以 run_meta 中记录的档位（k / max_context_chars / per_chunk_chars）为准，覆盖 config.json 默认值。"""
    eff = dict(config)
    meta = meta or {}
    snap = meta.get("config_snapshot") or {}
    for key in ("k", "max_context_chars", "max_chunk_chars", "per_chunk_chars"):
        if key in meta and meta[key] is not None:
            eff[key] = meta[key]
        elif key in snap and snap[key] is not None:
            eff[key] = snap[key]
    if "max_chunk_chars" not in eff and "per_chunk_chars" in eff:
        eff["max_chunk_chars"] = eff["per_chunk_chars"]
    if "per_chunk_chars" not in eff and "max_chunk_chars" in eff:
        eff["per_chunk_chars"] = eff["max_chunk_chars"]
    return eff


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="config.json")
    parser.add_argument("--questions", default="data/questions.json")
    parser.add_argument("--corpus", default="data/corpus.jsonl")
    parser.add_argument("--results", default="results/results.jsonl")
    parser.add_argument("--trace", default="results/trace.jsonl")
    parser.add_argument("--out-dir", default="results")
    parser.add_argument("--sampling", default="", choices=["", "stratified", "legacy"],
                        help="核查表抽样方式；默认取 config.json 的 citation_check_sampling（stratified）")
    parser.add_argument("--sample-size", type=int, default=0, help="覆写抽样条数（0=取 config）")
    parser.add_argument("--skip-citation-check", action="store_true", help="对照档位可不生成核查表")
    args = parser.parse_args()

    base_config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    questions = [Question(**q) for q in json.loads(Path(args.questions).read_text(encoding="utf-8"))]
    results = [QAResult(**r) for r in load_jsonl(args.results)]
    traces = load_jsonl(args.trace) if Path(args.trace).exists() else []
    corpus = load_corpus(args.corpus)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    meta_path = out_dir / "run_meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}
    config = effective_tier_config(base_config, meta)
    k = int(config["k"])

    schemes = [s for s in SCHEME_ORDER if any(r.scheme == s for r in results)]
    summaries = []
    for scheme in schemes:
        summary, _, _ = summarize(scheme, questions, results, traces, k)
        summaries.append(summary)
    packing = summarize_packing(traces, k)

    citation_rows = []
    sampling_info = None
    if not args.skip_citation_check:
        sampling = args.sampling or base_config.get("citation_check_sampling", "stratified")
        size = args.sample_size or int(base_config.get("citation_check_sample_size", DEFAULT_STRATA_SIZE))
        seed = int(base_config.get("seed", 42))
        per_tier = None
        legacy_qids = None
        if sampling == "stratified":
            per_tier = int(base_config.get("citation_check_per_tier", max(1, size // len(STRATA_ORDER))))
            legacy_qids = load_legacy_question_ids()
            quota_text = (
                " / ".join(f"{l}|{s} {per_tier}" for l, s in STRATA_ORDER)
                + f"（共 {per_tier * 4} 条；旧档位 {len(legacy_qids)} 个独立 question_id 优先保留）"
            )
        else:
            quota_text = "不分层（全池随机）"
        saved = load_annotations([out_dir / "citation_check.csv", out_dir / "citation_check_annotated.csv"])
        citation_rows = build_citation_sheet(
            schemes, questions, results, traces, corpus, size, seed,
            sampling=sampling, saved=saved, per_tier=per_tier, legacy_qids=legacy_qids,
        )
        sampling_info = {"sampling": sampling, "size": size, "seed": seed, "quota_text": quota_text}
        write_citation_sheet(citation_rows, out_dir, sampling_info)

    error_md, error_counts = build_error_cases(questions, results, traces, corpus)
    (out_dir / "error_cases.md").write_text(error_md, encoding="utf-8")
    png = make_figure(summaries, out_dir)

    tiers = collect_tiers(out_dir, summaries, config, meta)
    tier_png = make_tier_figure(tiers, out_dir) if len(tiers) >= 2 else None

    write_metrics_md(
        summaries, config, meta, error_counts, citation_rows, out_dir,
        len(corpus), len({q.id for q in questions}), packing=packing, tiers=tiers,
    )
    verdict_stats = summarize_verdict(citation_rows) if citation_rows else None
    payload = {
        "config": {
            "model": config.get("model"),
            "temperature": config.get("temperature"),
            "max_tokens": config.get("max_tokens"),
            "k": k,
            "max_context_chars": int(config["max_context_chars"]),
            "max_chunk_chars": (int(config.get("max_chunk_chars", config.get("per_chunk_chars", 800))) if is_new_packing(meta) else None),
            "per_chunk_chars": (int(config.get("per_chunk_chars", config.get("max_chunk_chars", 800))) if is_new_packing(meta) else None),
            "context_packing": meta.get("context_packing") or "drop_whole_chunk_legacy",
            "seed": config.get("seed"),
        },
        "run_meta": meta,
        "metrics": summaries,
        "packing": packing,
        "answer_verdict_stats": verdict_stats,
        "error_counts": error_counts,
        "citation_check_rows": len(citation_rows),
        "figure": str(png),
        "tier_figure": str(tier_png) if tier_png else None,
        "tiers": [
            {
                "label": t["label"],
                "dir": t["dir"],
                "config": t.get("config"),
                "metrics": [
                    {kk: m.get(kk) for kk in ("scheme", "k", "recall_at_k", "em", "f1", "false_refusal_rate",
                                              "correct_refusal_rate", "overall_accuracy", "avg_prompt_tokens",
                                              "avg_cost", "avg_latency_ms")}
                    for m in t.get("metrics", [])
                ],
            }
            for t in tiers
        ],
    }
    (out_dir / "metrics.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"评测完成：{len(summaries)} 个方案，{len(results)} 条结果（K={k}，上限={config['max_context_chars']}）")
    for s in summaries:
        rec = s.get("recall_at_k")
        rec_txt = f"  Recall@K={rec * 100:.1f}%" if rec is not None else ""
        print(
            f"  {s['scheme']:<9} EM={s['em']*100:.1f}%  F1={s['f1']*100:.1f}%  "
            f"误拒率={s['false_refusal_rate']*100:.1f}%  正确拒答率={s['correct_refusal_rate']*100:.1f}%  "
            f"总正确率={s['overall_accuracy']*100:.1f}%  时延={s['avg_latency_ms']:.0f}ms  单题成本={s['avg_cost']:.6f}CNY{rec_txt}"
        )
    if packing:
        print(f"  打包：len(context_ids)==K 比例 {packing['full_k_rate'] * 100:.1f}%，截断 {packing['truncated_chunks']} 段，丢弃 {packing['dropped_chunks']} 段")
    if citation_rows:
        hr = summarize_human_review(citation_rows)
        c = hr["counts"]
        print(f"  核查表 {len(citation_rows)} 条：人工判定 是{c['是']}/部分{c['部分']}/否{c['否']}/待填{c['待填']}，支持率 {hr['support_rate'] * 100:.1f}%")
    extra_txt = "citation_check_template.csv / citation_check.csv / citation_check.md、" if citation_rows else ""
    print(f"输出：{out_dir / 'metrics.md'}、{extra_txt}error_cases.md、figures/{png.name}、metrics.json")


if __name__ == "__main__":
    main()
