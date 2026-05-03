import json
from rank_bm25 import BM25Okapi

class BM25Retriever:
    def __init__(self, chunks_path):
        with open(chunks_path, "r", encoding="utf-8") as f:
            self.docs = json.load(f)

        self.corpus = [d["text"].lower().split() for d in self.docs]
        self.bm25 = BM25Okapi(self.corpus)

    def search(self, query, k=5):
        tokenized_query = query.lower().split()
        scores = self.bm25.get_scores(tokenized_query)

        ranked = sorted(
            enumerate(scores),
            key=lambda x: x[1],
            reverse=True
        )[:k]

        return [(self.docs[i], score) for i, score in ranked]