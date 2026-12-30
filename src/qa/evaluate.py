import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

REFUSAL_PATTERN = re.compile(r"无法回答|资料不足|没有足够|未能提供|not enough information|cannot be answered", re.I)
CITATION_PATTERN = re.compile(r"\[(P\d{4})\]")


def is_refusal(answer):
    return bool(REFUSAL_PATTERN.search(answer or ""))


def extract_citations(answer):
    return sorted(set(CITATION_PATTERN.findall(answer or "")))


def token_f1(pred, gold):
    pred_tokens = re.findall(r"\w+", (pred or "").lower())
    gold_tokens = re.findall(r"\w+", (gold or "").lower())
    if not pred_tokens or not gold_tokens:
        return 0.0
    common = Counter(pred_tokens) & Counter(gold_tokens)
    overlap = sum(common.values())
    if overlap == 0:
        return 0.0
    precision = overlap / len(pred_tokens)
    recall = overlap / len(gold_tokens)
    return 2 * precision * recall / (precision + recall)


def summarize(results_path, questions_path):
    results = [
        json.loads(line)
        for line in Path(results_path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    questions = {item["id"]: item for item in json.loads(Path(questions_path).read_text(encoding="utf-8"))}
    grouped = defaultdict(list)
    for item in results:
        grouped[item["scheme"]].append(item)
    summary = {}
    for scheme, rows in grouped.items():
        answerable = [r for r in rows if not questions[r["question_id"]]["is_impossible"]]
        unanswerable = [r for r in rows if questions[r["question_id"]]["is_impossible"]]
        summary[scheme] = {
            "count": len(rows),
            "answer_f1": round(
                sum(token_f1(r["answer"], questions[r["question_id"]]["answer"]) for r in answerable) / len(answerable),
                4,
            ) if answerable else 0.0,
            "refusal_rate": round(sum(r["is_refusal"] for r in unanswerable) / len(unanswerable), 4) if unanswerable else 0.0,
            "citation_rate": round(sum(bool(extract_citations(r["answer"])) for r in rows) / len(rows), 4),
            "avg_latency_ms": round(sum(r["latency_ms"] for r in rows) / len(rows), 1),
            "total_cost": round(sum(r["cost"] for r in rows), 6),
        }
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", default="results/results.jsonl")
    parser.add_argument("--questions", default="data/questions.json")
    args = parser.parse_args()
    print(json.dumps(summarize(args.results, args.questions), ensure_ascii=False, indent=2))
