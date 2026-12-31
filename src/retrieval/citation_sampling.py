"""引用人工核查表的四层定额抽样：保证旧档位全部独立题目保留且每层定额不变。"""

import random

TIERS = (("是", "B_bm25"), ("是", "C_vector"), ("否", "B_bm25"), ("否", "C_vector"))


def plan_stratified_sample(rows, legacy_question_ids, per_tier=22, seed=42):
    """rows 为候选作答样本字典列表，返回按 (answerable, scheme) 四层定额后的样本列表。"""
    rng = random.Random(seed)
    legacy = set(legacy_question_ids)
    selected = []
    for answerable, scheme in TIERS:
        candidates = sorted(
            (r for r in rows if r["answerable"] == answerable and r["scheme"] == scheme),
            key=lambda r: (r["question_id"], r["scheme"]),
        )
        picked = [r for r in candidates if r["question_id"] in legacy][:per_tier]
        used = {r["question_id"] for r in picked}
        rest = [r for r in candidates if r["question_id"] not in used]
        rng.shuffle(rest)
        picked.extend(rest[: max(0, per_tier - len(picked))])
        selected.extend(picked)
    covered = {r["question_id"] for r in selected}
    for qid in sorted(legacy - covered):
        candidates = [r for r in rows if r["question_id"] == qid]
        if not candidates:
            continue
        chosen = candidates[0]
        tier = (chosen["answerable"], chosen["scheme"])
        tier_rows = [r for r in selected if (r["answerable"], r["scheme"]) == tier]
        swappable = [r for r in tier_rows if r["question_id"] not in legacy]
        if not swappable:
            swappable = [r for r in tier_rows if r["question_id"] != qid]
        if swappable:
            selected.remove(swappable[0])
        selected.append(chosen)
    return selected
