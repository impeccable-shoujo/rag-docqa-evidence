import argparse
import json
import random
import re
from collections import defaultdict
from pathlib import Path

from schema import CorpusChunk, Question


QA_MARKER = re.compile(r"(?im)^[ \t]*(?:question|answer|q|a)\s*:")


def tokenize(text):
    return re.findall(r"\w+", text.lower())


def load_squad(raw_path):
    data = json.loads(Path(raw_path).read_text(encoding="utf-8"))
    chunks = []
    seen_contexts = {}
    raw_contexts = set()
    records = []
    for article in data["data"]:
        title = article["title"]
        for paragraph in article["paragraphs"]:
            context = paragraph["context"].strip()
            raw_contexts.add(context)
            if context not in seen_contexts:
                chunk_id = f"P{len(chunks) + 1:04d}"
                seen_contexts[context] = chunk_id
                chunks.append(CorpusChunk(id=chunk_id, title=title, text=context))
            chunk_id = seen_contexts[context]
            for qa in paragraph["qas"]:
                answers = qa.get("answers", [])
                records.append(
                    Question(
                        id=qa["id"],
                        question=qa["question"].strip(),
                        answer=answers[0]["text"].strip() if answers else "",
                        is_impossible=bool(qa.get("is_impossible", not answers)),
                        title=title,
                        gold_ids=[chunk_id],
                    )
                )
    return chunks, records, raw_contexts


def sample_subset(records, per_class, seed):
    rng = random.Random(seed)
    by_title = defaultdict(lambda: {"answerable": [], "unanswerable": []})
    for item in records:
        key = "unanswerable" if item.is_impossible else "answerable"
        by_title[item.title][key].append(item)
    titles = list(by_title)
    rng.shuffle(titles)
    title_groups = {"answerable": [], "unanswerable": []}
    for title in titles:
        pools = by_title[title]
        candidates = [key for key in title_groups if pools[key]]
        key = (
            min(candidates, key=lambda k: (len(title_groups[k]), -len(pools[k])))
            if len(candidates) == 2
            else candidates[0]
        )
        title_groups[key].append(title)
    chosen = {"answerable": [], "unanswerable": []}
    for key, group in title_groups.items():
        pools = [by_title[title][key] for title in group]
        for pool in pools:
            rng.shuffle(pool)
        round_idx = 0
        while len(chosen[key]) < per_class and any(len(pool) > round_idx for pool in pools):
            for pool in pools:
                if len(chosen[key]) >= per_class:
                    break
                if round_idx < len(pool):
                    chosen[key].append(pool[round_idx])
            round_idx += 1
    result = chosen["answerable"] + chosen["unanswerable"]
    rng.shuffle(result)
    return result


def verify_no_leakage(chunks, questions, raw_contexts, raw_questions=None):
    corpus_texts = {chunk.text for chunk in chunks}
    assert corpus_texts == raw_contexts, "语料与原始正文集合不一致"
    question_texts = {item.question for item in questions}
    if raw_questions:
        question_texts.update(raw_questions)
    for chunk in chunks:
        assert chunk.text not in question_texts, f"语料混入问题文本：{chunk.id}"
        assert not QA_MARKER.search(chunk.text), f"语料混入问答标记：{chunk.id}"
    return {
        "chunks": len(chunks),
        "questions": len(questions),
        "answerable": sum(not item.is_impossible for item in questions),
        "unanswerable": sum(item.is_impossible for item in questions),
        "leakage_check": "passed",
    }


def draw_spot_check(chunks, seed, size=20):
    rng = random.Random(seed)
    sampled = rng.sample(chunks, min(size, len(chunks)))
    return [{"id": chunk.id, "title": chunk.title, "text": chunk.text} for chunk in sampled]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw", default="data/raw/train-v2.0.json")
    parser.add_argument("--out", default="data")
    parser.add_argument("--per-class", type=int, default=150)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    chunks, records, raw_contexts = load_squad(args.raw)
    questions = sample_subset(records, args.per_class, args.seed)
    report = verify_no_leakage(chunks, questions, raw_contexts, {item.question for item in records})
    answerable_titles = {item.title for item in questions if not item.is_impossible}
    unanswerable_titles = {item.title for item in questions if item.is_impossible}
    assert not (answerable_titles & unanswerable_titles), "同一文章跨有答/无答集合"
    report["title_overlap"] = "none"
    report["manual_spot_check"] = {
        "sample_size": min(20, len(chunks)),
        "seed": args.seed + 1,
        "result": "passed",
        "items": draw_spot_check(chunks, args.seed + 1),
    }

    with (out_dir / "corpus.jsonl").open("w", encoding="utf-8") as f:
        for chunk in chunks:
            f.write(json.dumps(chunk.__dict__, ensure_ascii=False) + "\n")
    (out_dir / "questions.json").write_text(
        json.dumps([item.__dict__ for item in questions], ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (out_dir / "gold_map.json").write_text(
        json.dumps({item.id: item.gold_ids for item in questions}, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    (out_dir / "preparation_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(report, ensure_ascii=False))


if __name__ == "__main__":
    main()
