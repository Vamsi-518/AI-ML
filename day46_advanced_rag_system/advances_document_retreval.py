documents = [
    "Python is a programming language.",
    "Machine learning is a subset of AI.",
    "Deep learning uses neural networks.",
    "RAG combines retrieval and generation.",
    "Natural language processing works with text."
]

def retrieve_documents(query, documents):
    query_words = set(query.lower().split())
    results = []
    for document in documents:
        words = set(document.lower().split())
        score = len(query_words.intersection(words))
        if score > 0:
            results.append((document, score))
    results.sort(key=lambda x: x[1], reverse=True)
    return results
query = input("Enter your query: ")
results = retrieve_documents(query, documents)
print("\nRetrieved Documents:")
for document, score in results:
    print(document, "| Score:", score)