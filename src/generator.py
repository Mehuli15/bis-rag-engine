def generate_explanation(standards):
    explanations = []
    for s in standards:
        explanations.append(f"{s} - Relevant standard for the given product.")

    return explanations