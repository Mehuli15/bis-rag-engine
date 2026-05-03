import json
import numpy as np
from sentence_transformers import SentenceTransformer
import faiss
import time

# ======================
# LOAD DATA
# ======================
chunks = json.load(open("data/chunks.json", encoding="utf-8"))
texts = [c["text"] for c in chunks]

print(f"Loaded {len(texts)} chunks")

# ======================
# MODEL (FAST CPU CONFIG)
# ======================
model = SentenceTransformer("all-MiniLM-L6-v2", device="cpu")

# 🔥 SPEED BOOST SETTINGS
BATCH_SIZE = 64   # increase if RAM allows (try 128 if stable)

# ======================
# EMBEDDING
# ======================
print("Encoding embeddings (FAST MODE)...")

start = time.time()

embeddings = model.encode(
    texts,
    batch_size=BATCH_SIZE,
    show_progress_bar=True,
    convert_to_numpy=True,
    normalize_embeddings=True  # improves FAISS + speed stability
)

print(f"Encoding done in {time.time() - start:.2f}s")

# ======================
# SAVE
# ======================
np.save("data/embeddings.npy", embeddings.astype("float32"))

# ======================
# BUILD FAISS INDEX (FASTER METHOD)
# ======================
dim = embeddings.shape[1]

index = faiss.IndexFlatIP(dim)  # INNER PRODUCT (faster + better with normalized vectors)
index.add(embeddings.astype("float32"))

faiss.write_index(index, "data/faiss.index")

print("Saved FAISS index + embeddings")