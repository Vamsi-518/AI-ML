documents = [
    "Python is used in AI development",
    "Machine learning uses training data",
    "Deep learning uses neural networks"
]

query = "Python AI"

query_words = set(query.lower().split())

for document in documents:
    document_words = set(document.lower().split())
    score = len(query_words.intersection(document_words))
    print("Document:", document)
    print("Matching Score:", score)
    print()