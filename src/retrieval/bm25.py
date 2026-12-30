import json
import math
import re
from collections import Counter
from pathlib import Path

from schema import CorpusChunk, RetrievalHit


def tokenize(text):
    return re.findall(r"\w+", text.lower())


def load_chunks(path):
    return [
        CorpusChunk(**json.loads(line))
        for line in Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


class BM25Retriever:
    def __init__(self, chunks, k1=1.5, b=0.75):
        self.chunks = chunks
        self.k1 = k1
        self.b = b
        self.docs = [tokenize(chunk.text) for chunk in chunks]
        self.lengths = [len(doc) for doc in self.docs]
        self.avgdl = sum(self.lengths) / len(self.lengths) if self.lengths else 0.0
        self.tf = [Counter(doc) for doc in self.docs]
        df = Counter()
        for doc in self.docs:
            for term in set(doc):
                df[term] += 1
        n = len(chunks)
        # 平滑 IDF 避免单文档词导致分母为零，长度归一化抵消长段落的天然词频优势
        self.idf = {
            term: math.log(1 + (n - freq + 0.5) / (freq + 0.5))
            for term, freq in df.items()
        }

    def retrieve(self, query, k=5):
        terms = tokenize(query)
        scored = []
        for idx, chunk in enumerate(self.chunks):
            dl = self.lengths[idx]
            score = 0.0
            for term in terms:
                tf = self.tf[idx].get(term, 0)
                if tf == 0:
                    continue
                denom = tf + self.k1 * (1 - self.b + self.b * dl / self.avgdl)
                score += self.idf.get(term, 0.0) * tf * (self.k1 + 1) / denom
            if score > 0:
                scored.append((score, chunk))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [RetrievalHit(chunk_id=c.id, score=s, text=c.text) for s, c in scored[:k]]
