def rerank(semantic, keyword, chunks, top_k=5):
    scores = {}

    for idx, score in semantic:
        scores[idx] = scores.get(idx, 0) + 0.7 * score

    for idx, score in keyword:
        scores[idx] = scores.get(idx, 0) + 0.3 * score

    ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    results = []
    for idx, _ in ranked[:top_k]:
        text = chunks[idx]
        std_id = text.split()[0] + " " + text.split()[1]
        results.append(std_id)

    return list(set(results))