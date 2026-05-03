import json

INPUT_FILE = "data/cleaned.json"
OUTPUT_FILE = "data/chunks.json"

CHUNK_SIZE = 200  # words

def split_text(text, chunk_size):
    words = text.split()
    return [
        " ".join(words[i:i + chunk_size])
        for i in range(0, len(words), chunk_size)
    ]

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

chunks = []

for item in data:
    parts = split_text(item["text"], CHUNK_SIZE)

    for i, part in enumerate(parts):
        chunks.append({
            "id": item["id"],
            "category": item["category"],
            "text": part
        })

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(chunks, f, indent=2)

print(f"✅ Created {len(chunks)} chunks")