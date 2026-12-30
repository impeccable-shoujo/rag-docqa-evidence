"""三方案共用的 Prompt 骨架与回答解析。

公平性约束：A/B/C 使用同一套 system 规则与同一段 user 模板，
唯一差别是【资料】块里有没有检索片段（A_direct 为“（空）”，B/C 为 Top-K 带编号片段）。
"""

import re

REFUSAL_TOKEN = "无法回答"
# 片段编号为 P + 数字：A 的语料 P0001…P9999 为 4 位，超过 10000 后为 5 位（P10000…），故兼容 3–5 位
CITATION_RE = re.compile(r"\[(P\d{3,5})\]")
EMPTY_CONTEXT = "（空）"

SYSTEM_PROMPT = (
    "你是严格的问答助手，必须遵守以下规则：\n"
    "1. 如果【资料】为（空），请直接回答问题；若题目信息不足或你不确定答案，只输出：无法回答。\n"
    "2. 如果【资料】给出了带编号的片段，只能依据这些片段作答，不得使用资料之外的知识；"
    "答案末尾用方括号标出所依据的片段编号，格式如 [P001]；"
    "若片段不足以回答问题，只输出：无法回答，不要标注任何编号。\n"
    "3. 答案尽可能简短：能用一个词或短语回答的，不要写成句子。\n"
    "4. 除答案本身与片段编号外，不要输出任何解释。"
)

USER_TEMPLATE = "【资料】\n{context}\n\n【问题】\n{question}"

_EN_REFUSALS = {
    "unanswerable",
    "cannotanswer",
    "cannotbeanswered",
    "can not be answered",
    "notanswerable",
    "noanswer",
    "unknown",
    "idontknow",
    "无法确定",
    "不知道",
}


DEFAULT_MAX_CHUNK_CHARS = 800


def format_context(hits, max_chars, max_chunk_chars=DEFAULT_MAX_CHUNK_CHARS, guarantee_k=True):
    """返回 (context, kept_ids, dropped_ids, truncated_ids, char_usage)。

    guarantee_k=True 时先按 max_chunk_chars 截断每段，并为剩余段预留预算，保证 K 段全部保留；
    guarantee_k=False 沿用旧档位「按排名整段丢弃」逻辑，供 K=5/6000 回归复现。
    """
    max_chars = int(max_chars)
    max_chunk_chars = int(max_chunk_chars)
    if not hits:
        return EMPTY_CONTEXT, [], [], [], {
            "used_chars": 0, "budget_chars": max_chars, "truncated_chars": 0
        }
    full_lines = [f"[{hit.chunk_id}] {hit.text.strip()}" for hit in hits]
    ids = [hit.chunk_id for hit in hits]
    if not guarantee_k:
        lines, kept, used = [], [], 0
        for line, cid in zip(full_lines, ids):
            if lines and used + len(line) + 1 > max_chars:
                break
            if not lines and len(line) > max_chars:
                line = line[:max_chars]
            lines.append(line)
            kept.append(cid)
            used += len(line) + 1
        dropped = [cid for cid in ids if cid not in kept]
        return "\n".join(lines), kept, dropped, [], {
            "used_chars": used, "budget_chars": max_chars, "truncated_chars": 0
        }
    capped = [line[:max_chunk_chars] for line in full_lines]
    lines, truncated, truncated_chars = [], [], 0
    used = 0
    for i, (line, cap) in enumerate(zip(full_lines, capped)):
        remaining = len(full_lines) - i - 1
        floor = min(min(len(c) for c in capped[i + 1:]), max_chunk_chars) if remaining else 0
        room = max_chars - used - remaining * floor - remaining
        alloc = min(len(cap), max(0, room))
        piece = cap[:alloc]
        lines.append(piece)
        if len(piece) < len(line):
            truncated.append(ids[i])
            truncated_chars += len(line) - len(piece)
        used += len(piece) + (1 if remaining else 0)
    return "\n".join(lines), ids, [], truncated, {
        "used_chars": used, "budget_chars": max_chars, "truncated_chars": truncated_chars
    }


def build_messages_with_stats(
    question, hits=(), max_chars=4500, max_chunk_chars=DEFAULT_MAX_CHUNK_CHARS, guarantee_k=True
):
    """返回 (messages, kept_ids, dropped_ids, truncated_ids, char_usage)。"""
    context, kept, dropped, truncated, usage = format_context(
        hits, max_chars, max_chunk_chars, guarantee_k
    )
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": USER_TEMPLATE.format(context=context, question=question)},
    ]
    return messages, kept, dropped, truncated, usage


def build_messages(question, hits=(), max_chars=4500, max_chunk_chars=DEFAULT_MAX_CHUNK_CHARS, guarantee_k=True):
    """返回 (messages, kept_ids, dropped_ids)。hits 为空即 A_direct 的输入条件。"""
    messages, kept, dropped, _, _ = build_messages_with_stats(
        question, hits, max_chars, max_chunk_chars, guarantee_k
    )
    return messages, kept, dropped


def is_refusal_answer(answer):
    """统一拒答判定：去掉空白标点后以“无法回答/无法作答”开头，或整句等于常见拒答短语。"""
    a = re.sub(r"[\s。.!！,，、;；:：\"'“”‘’]", "", answer).lower()
    if not a:
        return False
    if a.startswith("无法回答") or a.startswith("无法作答"):
        return True
    return a in _EN_REFUSALS


def parse_answer(raw):
    """解析模型输出：拆出 cited_ids、清洗答案正文、标注是否拒答。"""
    text = (raw or "").strip()
    cited = []
    for cid in CITATION_RE.findall(text):
        if cid not in cited:
            cited.append(cid)
    cleaned = CITATION_RE.sub("", text)
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" \t\n，,。.;；:：")
    cleaned = re.sub(r"^(来源|来源片段|引用|出处|sources?)\s*[:：]\s*", "", cleaned, flags=re.I)
    refusal = is_refusal_answer(cleaned)
    if refusal:
        cited = []
    return cleaned, cited, refusal
