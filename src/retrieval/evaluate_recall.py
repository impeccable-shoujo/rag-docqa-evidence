import argparse
import json
import time
from pathlib import Path

from src.retrieval.bm25 import BM25Retriever, load_chunks
from src.retrieval.vector import VectorRetriever


def run(retriever, questions, gold_map, ks):
    hits_by_question = {}
    latency = []
    for item in questions:
        if item["is_impossible"]:
            continue
        start = time.perf_counter()
        hits = retriever.retrieve(item["question"], max(ks))
        latency.append((time.perf_counter() - start) * 1000)
        hits_by_question[item["id"]] = [hit.chunk_id for hit in hits]
    answerable = [item for item in questions if not item["is_impossible"]]
    scores = {}
    for k in ks:
        hit_count = sum(
            1
            for item in answerable
            if set(gold_map[item["id"]]) & set(hits_by_question[item["id"]][:k])
        )
        scores[f"Recall@{k}"] = round(hit_count / len(answerable), 4)
    scores["avg_latency_ms"] = round(sum(latency) / len(latency), 2)
    scores["empty_rate"] = round(
        sum(not hits_by_question[item["id"]] for item in answerable) / len(answerable), 4
    )
    return scores, hits_by_question


def collect_misses(questions, gold_map, hits_by_question, max_k):
    misses = []
    for item in questions:
        if item["is_impossible"]:
            continue
        gold = gold_map[item["id"]]
        top_ids = hits_by_question[item["id"]][:max_k]
        if set(gold) & set(top_ids):
            continue
        misses.append(
            {
                "question_id": item["id"],
                "question": item["question"],
                "answer": item["answer"],
                "gold_ids": gold,
                "top_ids": top_ids,
            }
        )
    return misses


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--k", type=int, nargs="+", default=[1, 3, 5, 10])
    parser.add_argument("--vector", action="store_true")
    parser.add_argument("--dump", default="results/cache/recall_details.json")
    args = parser.parse_args()

    chunks = load_chunks("data/corpus.jsonl")
    questions = json.loads(Path("data/questions.json").read_text(encoding="utf-8"))
    gold_map = json.loads(Path("data/gold_map.json").read_text(encoding="utf-8"))

    bm25 = BM25Retriever(chunks)
    bm25_scores, bm25_hits = run(bm25, questions, gold_map, args.k)
    print("BM25")
    print(json.dumps(bm25_scores, ensure_ascii=False, indent=2))
    output = {
        "bm25": bm25_scores,
        "bm25_hits": bm25_hits,
        "bm25_misses": collect_misses(questions, gold_map, bm25_hits, max(args.k)),
    }

    if args.vector:
        vector = VectorRetriever(chunks)
        vector_scores, vector_hits = run(vector, questions, gold_map, args.k)
        print("Vector")
        print(json.dumps(vector_scores, ensure_ascii=False, indent=2))
        output["vector"] = vector_scores
        output["vector_hits"] = vector_hits
        output["vector_misses"] = collect_misses(questions, gold_map, vector_hits, max(args.k))

    dump_path = Path(args.dump)
    dump_path.parent.mkdir(parents=True, exist_ok=True)
    dump_path.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
