import json
from pathlib import Path

import numpy as np

from schema import RetrievalHit
from src.retrieval.bm25 import load_chunks

DEFAULT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


class VectorRetriever:
    def __init__(self, chunks, model_name=DEFAULT_MODEL, cache_dir="results/cache", device=None):
        self.chunks = chunks
        self.model_name = model_name
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.index_path = self.cache_dir / "vec_index.npy"
        self.ids_path = self.cache_dir / "ids.json"
        self.ids = [chunk.id for chunk in chunks]
        self.text_by_id = {chunk.id: chunk.text for chunk in chunks}
        self.vectors, self.model = self._load_or_build(device)

    def _load_or_build(self, device):
        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer(self.model_name, device=device)
        if self.index_path.exists() and self.ids_path.exists():
            meta = json.loads(self.ids_path.read_text(encoding="utf-8"))
            if meta.get("model") == self.model_name and meta.get("ids") == self.ids:
                vectors = np.load(self.index_path)
                if vectors.shape == (len(self.ids), 384):
                    return vectors, model
        vectors = model.encode(
            [chunk.text for chunk in self.chunks],
            batch_size=64,
            normalize_embeddings=True,
            show_progress_bar=False,
        ).astype(np.float32)
        np.save(self.index_path, vectors)
        self.ids_path.write_text(
            json.dumps({"model": self.model_name, "ids": self.ids}, ensure_ascii=False),
            encoding="utf-8",
        )
        return vectors, model

    def retrieve(self, query, k=5):
        query_vec = np.asarray(
            self.model.encode(query, normalize_embeddings=True), dtype=np.float32
        ).reshape(-1)
        scores = self.vectors @ query_vec
        top = np.argsort(-scores)[:k]
        return [
            RetrievalHit(
                chunk_id=self.ids[idx],
                score=float(scores[idx]),
                text=self.text_by_id[self.ids[idx]],
            )
            for idx in top
        ]
