"""从引用片段中抽取命中模型答案的原文句窗口，供引用人工核查表独立复核备注。"""

import json
import re
from pathlib import Path

STOPWORDS = {
    "the", "a", "an", "of", "to", "in", "on", "at", "for", "by", "with", "from",
    "as", "is", "are", "was", "were", "be", "been", "or", "and", "its", "it",
    "that", "which", "who", "whom", "what", "when", "where", "how", "did", "do",
    "does", "had", "has", "have", "not", "no", "but", "than", "then", "into",
}

SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'(\[])")
WORD_RE = re.compile(r"[a-z0-9]+")


def _load_corpus(corpus):
    if corpus is None:
        corpus = Path("data/corpus.jsonl")
    if isinstance(corpus, (str, Path)):
        return {
            item["id"]: item["text"]
            for line in Path(corpus).read_text(encoding="utf-8").splitlines()
            if line.strip()
            for item in [json.loads(line)]
        }
    return corpus


def _terms(text):
    return {t for t in WORD_RE.findall((text or "").lower()) if t not in STOPWORDS and len(t) > 1}


def _split_sentences(text):
    parts = [p.strip() for p in SENTENCE_SPLIT.split(text.strip()) if p.strip()]
    return parts or [text.strip()]


def extract_evidence_window(chunk_id, model_answer, corpus=None, max_chars=760):
    """返回单个片段中最贴近 model_answer 的原文句窗口，保留 [编号] 前缀。"""
    corpus = _load_corpus(corpus)
    raw = corpus.get(chunk_id)
    text = raw.get("text", "") if isinstance(raw, dict) else (raw or "")
    if not text:
        return f"[{chunk_id}] （语料中未找到该编号）"
    prefix = f"[{chunk_id}] "
    budget = max(120, max_chars - len(prefix))
    sentences = _split_sentences(text)
    answer_terms = _terms(model_answer)
    best_idx, best_score = 0, -1.0
    for idx, sent in enumerate(sentences):
        terms = _terms(sent)
        overlap = len(answer_terms & terms)
        numbers = {t for t in answer_terms if any(ch.isdigit() for ch in t)}
        score = overlap + 1.5 * len(numbers & terms)
        if score > best_score:
            best_idx, best_score = idx, score
    if best_score <= 0 and len(sentences[0]) <= budget:
        return prefix + sentences[0]
    selected = [sentences[best_idx]]
    used = len(sentences[best_idx])
    left, right = best_idx - 1, best_idx + 1
    while left >= 0 or right < len(sentences):
        left_ok = left >= 0 and used + len(sentences[left]) + 1 <= budget
        right_ok = right < len(sentences) and used + len(sentences[right]) + 1 <= budget
        if not (left_ok or right_ok):
            break
        if right_ok and (not left_ok or best_score > 0):
            selected.append(sentences[right])
            used += len(sentences[right]) + 1
            right += 1
        else:
            selected.insert(0, sentences[left])
            used += len(sentences[left]) + 1
            left -= 1
    while len(selected) > 1 and used > budget:
        if selected[-1] is not sentences[best_idx]:
            used -= len(selected.pop()) + 1
        else:
            used -= len(selected.pop(0)) + 1
    window = " ".join(selected)
    if len(window) > budget:
        window = window[:budget].rstrip() + "…"
    return prefix + window


def extract_evidence_excerpt(chunk_id, model_answer, cited_ids=(), corpus=None, max_chars=760, max_chunks=3):
    """按引用编号顺序拼接句窗口；chunk_id 优先置顶，多个编号用 ' || ' 连接。"""
    ids = []
    for cid in [chunk_id, *cited_ids]:
        if cid and cid not in ids:
            ids.append(cid)
    windows = [extract_evidence_window(cid, model_answer, corpus, max_chars) for cid in ids[:max_chunks]]
    return " || ".join(windows)
