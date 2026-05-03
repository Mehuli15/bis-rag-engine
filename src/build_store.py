import json
import numpy as np

DATA_PATH = "data/cleaned_chunks.json"
EMB_PATH = "data/embeddings.npy"
OUT_PATH = "data/vector_store.json"

with open(DATA_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

embeddings = np.load(EMB_PATH)

store = []

for i in range(len(data)):
    item = data[i]

    store.append({
        "id": item.get("id", ""),
        "category": item.get("category", "other"),
        "text": item.get("text", ""),
        "embedding": embeddings[i].tolist()
    })

with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(store, f)

print("✅ Vector store created:", len(store))