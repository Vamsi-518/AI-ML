documents = [
    "Python is a programming language.",
    "Python supports artificial intelligence.",
    "The weather is sunny today.",
    "Python is widely used in machine learning.",
    "I like playing cricket."
]
def compress_context(query, documents):
    query_words = set(query.lower().split())
    relevant_documents = []
    for document in documents:
        words = set(document.lower().split())
        score = len(query_words.intersection(words))
        if score > 0:
            relevant_documents.append((document, score))
    relevant_documents.sort(
        key=lambda item: item[1],
        reverse=True
    )
    return [item[0] for item in relevant_documents]
query = input("Enter your question: ")
results = compress_context(query, documents)
print("\nCompressed Context:")
for result in results:
    print(result)