import numpy as np
import faiss
import json
import re
import time
from sentence_transformers import SentenceTransformer, CrossEncoder

# -------------------------------
# LOAD MODELS (ONCE)
# -------------------------------
model = SentenceTransformer("all-MiniLM-L6-v2")

# 🔥 RERANKER
reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')


# -------------------------------
# LOAD DATA
# -------------------------------
embeddings = np.load("data/embeddings.npy")
index = faiss.read_index("data/faiss.index")

with open("data/cleaned_chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)


# -------------------------------
# HELPERS
# -------------------------------
def normalize(text):
    return re.sub(r"\s+", " ", str(text)).lower().strip()


def extract_std(text):
    matches = re.findall(r"IS\s*\d+\s*(?:\([^)]+\))?\s*:\s*\d{4}", text)
    if matches:
        return matches[0].replace("  ", " ").strip()
    return text[:20]


# -------------------------------
# 🔥 FINAL RETRIEVE FUNCTION
# -------------------------------
def retrieve(query, top_k=15, final_k=5):
    start_time = time.time()  # ⏱ start latency

    # Step 1: Embed query
    query_emb = model.encode([query])
    query_emb = np.array(query_emb).astype("float32")

    # Step 2: FAISS search
    scores, indices = index.search(query_emb, top_k)

    candidates = []
    texts = []

    for i, idx in enumerate(indices[0]):
        if idx == -1:
            continue

        chunk = chunks[idx]
        text = chunk.get("text", "")

        candidates.append({
            "id": extract_std(text),
            "text": text,
            "category": chunk.get("category", "general"),  # ✅ safe for UI
            "faiss_score": float(scores[0][i])  # keep if needed
        })

        texts.append(text)

    # Step 3: 🔥 RERANKING
    if texts:
        pairs = [(query, text) for text in texts]
        rerank_scores = reranker.predict(pairs)

        for i in range(len(candidates)):
            candidates[i]["score"] = float(rerank_scores[i])  # ✅ final score

    # Step 4: Sort by rerank score
    candidates = sorted(candidates, key=lambda x: x["score"], reverse=True)

    # Step 5: Latency
    latency = time.time() - start_time

    # Step 6: Return top results + latency
    return candidates[:final_k], latency