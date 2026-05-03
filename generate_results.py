from src.retriever import retrieve
import json

INPUT_FILE = "data/public_test_set.json"
OUTPUT_FILE = "results.json"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

final_results = []

for item in data:
    query = item["query"]

    # Handle both formats safely
    expected = item.get("expected_standards", item.get("ground_truth", []))

    if isinstance(expected, str):
        expected = [expected]

    results, latency = retrieve(query)

    retrieved = [r["id"] for r in results]

    final_results.append({
        "query": query,
        "expected_standards": expected,
        "retrieved_standards": retrieved,
        "latency_seconds": latency
    })

with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(final_results, f, indent=2)

print("✅ results.json generated successfully")