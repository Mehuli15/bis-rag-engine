from retriever import retrieve

def answer_query(query):
    results = retrieve(query)

    context = "\n".join([r["text"] for r in results])

    answer = f"""
Top relevant BIS Standards:

{context}

Query: {query}
"""

    return answer


if __name__ == "__main__":
    while True:
        q = input("\nAsk your question: ")
        print(answer_query(q))