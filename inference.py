import json
import time
from src.retriever import retrieve


def run_pipeline(query):
    start = time.time()

    docs = retrieve(query, top_k=15)

    # CLEAN standard extraction
    retrieved = []
    for d in docs:
        if d["id"] not in retrieved:
            retrieved.append(d["id"])

    latency = time.time() - start

    return retrieved[:5], latency


def main(input_path, output_path):
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    output = []

    for item in data:
        query = item["query"]

        retrieved_standards, latency = run_pipeline(query)

        output.append({
            "id": item["id"],
            "query": query,
            "expected_standards": item.get("expected_standards", []),
            "retrieved_standards": retrieved_standards,
            "latency_seconds": round(latency, 4)
        })

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print(f"Saved → {output_path}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    main(args.input, args.output)