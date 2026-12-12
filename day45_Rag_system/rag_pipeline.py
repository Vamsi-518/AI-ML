documents = [
    "Python is a programming language.",
    "Machine learning learns patterns from data.",
    "Artificial intelligence enables smart machines."
]
question = input("Ask a question: ")
matched_documents = []
for document in documents:
    words = set(document.lower().split())
    query_words = set(question.lower().split())
    score = len(words.intersection(query_words))
    if score > 0:
        matched_documents.append(document)
context = "\n".join(matched_documents)
print("\nRetrieved Context:")
print(context if context else "No relevant information found.")