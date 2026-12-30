"""三方案共用的 Prompt 骨架、上下文打包与回答解析。

公平性约束：A/B/C 使用同一套 system 规则与同一段 user 模板，
唯一差别是【资料】块里有没有检索片段（A_direct 为“（空）”，B/C 为 Top-K 带编号片段）。

上下文打包（issue #5 改造）：从「按排名整段丢弃」改为「按段截断 + 保证保留 K 段」。
给定 Top-K 片段与 max_chars 字符预算，先把每段截断到 per_chunk_chars 上限；
若总需求超预算则按水量分配（短段先拿满、余量均分给长段），最后保证 K 段全部保留；
若总需求不超预算，则把剩余预算按排名优先回填给被截断的片段，尽量恢复原文、避免无谓截断；
每段实际占用字符与是否被截断记录在 trace 的 context_chars / truncated_ids 中。
"""

import re

REFUSAL_TOKEN = "无法回答"
# 片段编号为 P + 数字：A 的语料 P0001…P9999 为 4 位，超过 10000 后为 5 位（P10000…），故兼容 3–5 位
CITATION_RE = re.compile(r"\[(P\d{3,5})\]")
EMPTY_CONTEXT = "（空）"
DEFAULT_PER_CHUNK_CHARS = 800
MIN_KEEP_CHARS = 40
TRUNCATION_MARK = "…"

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


def pack_context(hits, max_chars, per_chunk_chars=DEFAULT_PER_CHUNK_CHARS):
    """把 Top-K 检索结果打包成带编号的片段块，按段截断并保证 K 段全部保留。

    返回 dict：
      text            拼好的上下文（含 [Pxxx] 前缀）
      kept            实际进入上下文的片段编号（按段截断设计下等于全部 hits 的编号，即 K 段）
      dropped         未进入上下文的片段编号（正常为 0 条，保留字段兼容旧 trace）
      truncated       被截断的片段编号
      chars           {chunk_id: 该段在上下文中的字符数（含截断标记，不含 [Pxxx] 前缀）}
      used_chars      上下文总字符数
      budget_exceeded 预算小到连每段最小保留长度都放不下时为 True（正常情况下为 False）
    """
    if not hits:
        return {
            "text": EMPTY_CONTEXT,
            "kept": [],
            "dropped": [],
            "truncated": [],
            "chars": {},
            "used_chars": len(EMPTY_CONTEXT),
            "truncated_chars": 0,
            "budget_exceeded": False,
        }
    ids = [h.chunk_id for h in hits]
    texts = [" ".join((h.text or "").split()) for h in hits]
    n = len(hits)
    # 固定开销：[Pxxx] + 空格前缀，加上段间的换行
    overhead = sum(len(cid) + 3 for cid in ids) + (n - 1)
    available = max_chars - overhead
    caps = [min(len(texts[i]), per_chunk_chars) for i in range(n)]
    budget_exceeded = False

    if sum(caps) <= available:
        alloc = list(caps)
        # 余量分配：总预算还有剩余时，按排名优先级把余量还给被截断的片段（尽量恢复原文，避免无谓截断）
        remain = available - sum(alloc)
        for i in range(n):
            if remain <= 0:
                break
            if alloc[i] < len(texts[i]):
                give = min(len(texts[i]) - alloc[i], remain)
                alloc[i] += give
                remain -= give
    else:
        # 水量分配：短段按原文占满，余量均分给长段（每段不超过 per_chunk_chars）
        alloc = [0] * n
        remain = available
        for rank, i in enumerate(sorted(range(n), key=lambda j: (len(texts[j]), j))):
            slots_left = n - rank
            fair = remain // slots_left if slots_left > 0 else 0
            alloc[i] = max(0, min(len(texts[i]), per_chunk_chars, fair))
            remain -= alloc[i]
        floor = [min(len(texts[i]), MIN_KEEP_CHARS) for i in range(n)]
        if any(alloc[i] < floor[i] for i in range(n)):
            alloc = [max(alloc[i], floor[i]) for i in range(n)]
            budget_exceeded = True

    blocks, kept, truncated, chars = [], [], [], {}
    truncated_chars = 0
    for i in range(n):
        text, cut = texts[i], alloc[i]
        if cut <= 0:
            piece = ""
        elif cut < len(text):
            # 预留 1 个字符给截断标记，保证整段占用不超过分到的字符配额
            piece = text[: max(0, cut - 1)].rstrip() + TRUNCATION_MARK
            truncated.append(ids[i])
            truncated_chars += len(text) - len(piece)
        else:
            piece = text
        blocks.append(f"[{ids[i]}] {piece}")
        kept.append(ids[i])
        chars[ids[i]] = len(piece)
    context = "\n".join(blocks)
    kept_set = set(kept)
    return {
        "text": context,
        "kept": kept,
        "dropped": [cid for cid in ids if cid not in kept_set],
        "truncated": truncated,
        "chars": chars,
        "used_chars": len(context),
        "truncated_chars": truncated_chars,
        "budget_exceeded": budget_exceeded,
    }


def format_context(hits, max_chars, max_chunk_chars=DEFAULT_PER_CHUNK_CHARS, guarantee_k=True):
    """共享契约接口：返回 (context, kept_ids, dropped_ids, truncated_ids, char_usage)。

    guarantee_k=True 走 issue #5 的「按段截断 + 保证保留 K 段 + 余量回填」；
    guarantee_k=False 复现旧档位「按排名整段丢弃」逻辑（供旧档位回归对照）。
    """
    if not hits:
        return EMPTY_CONTEXT, [], [], [], {
            "used_chars": 0, "budget_chars": int(max_chars), "truncated_chars": 0
        }
    if guarantee_k:
        packed = pack_context(hits, max_chars, max_chunk_chars)
        return (
            packed["text"],
            packed["kept"],
            packed["dropped"],
            packed["truncated"],
            {
                "used_chars": packed["used_chars"],
                "budget_chars": int(max_chars),
                "truncated_chars": packed["truncated_chars"],
            },
        )
    # 旧档位：按排名整段丢弃放不下的片段
    lines, kept, dropped, used = [], [], [], 0
    for hit in hits:
        line = f"[{hit.chunk_id}] {hit.text.strip()}"
        if lines and used + len(line) + 1 > max_chars:
            break
        if not lines and len(line) > max_chars:
            line = line[:max_chars]
        lines.append(line)
        kept.append(hit.chunk_id)
        used += len(line) + 1
    dropped = [h.chunk_id for h in hits if h.chunk_id not in kept]
    return "\n".join(lines), kept, dropped, [], {
        "used_chars": used, "budget_chars": int(max_chars), "truncated_chars": 0
    }


def build_messages_with_stats(
    question, hits=(), max_chars=4500, max_chunk_chars=DEFAULT_PER_CHUNK_CHARS, guarantee_k=True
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


def build_messages(question, hits=(), max_chars=4500, max_chunk_chars=DEFAULT_PER_CHUNK_CHARS, guarantee_k=True):
    """共享契约接口：返回 (messages, kept_ids, dropped_ids)。hits 为空即 A_direct 的输入条件。"""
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
