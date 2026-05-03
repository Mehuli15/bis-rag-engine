import os
import json
import re
from src.pdf_loader import extract_text

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF_PATH = os.path.join(BASE_DIR, "data", "bias.pdf")
OUTPUT_PATH = os.path.join(BASE_DIR, "data", "chunks.json")

def split_into_chunks(text):
    pattern = r"(IS\s*\d+)"
    parts = re.split(pattern, text)

    chunks = []
    current = ""

    for part in parts:
        if re.match(pattern, part):
            if current.strip():
                chunks.append(current.strip())
            current = part
        else:
            current += " " + part

    if current.strip():
        chunks.append(current.strip())

    return chunks


if __name__ == "__main__":
    text = extract_text(PDF_PATH)
    chunks = split_into_chunks(text)

    data = []

    for i, c in enumerate(chunks):
        if len(c.strip()) < 40:
            continue

        match = re.search(r"(IS\s*\d+)", c)
        id_ = match.group(1) if match else f"CHUNK_{i}"

        data.append({
            "id": id_,
            "text": c
        })

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    print(f"✅ Extracted {len(data)} chunks successfully")