import json

INPUT_PATH = "data/chunks.json"
OUTPUT_PATH = "data/cleaned_chunks.json"

def clean_text(text):
    return " ".join(text.split()).strip()

with open(INPUT_PATH, "r", encoding="utf-8") as f:
    data = json.load(f)

cleaned = []

for item in data:
    cleaned.append({
        "id": item.get("id", ""),
        "category": item.get("category", "other"),
        "text": clean_text(
            item.get("text") or item.get("chunks") or item.get("description") or ""
        )
    })

print(f"✅ Cleaned {len(cleaned)} standards and saved to {OUTPUT_PATH}")

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2)