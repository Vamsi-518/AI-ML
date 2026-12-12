documents = [
    "Python is a programming language",
    "Python is used in AI",
    "Java is another programming language",
    "Machine learning uses Python"
]
query = "Python programming"
query_words = set(query.lower().split())
ranked_documents = []
for document in documents:
    words = set(document.lower().split())
    score = len(query_words.intersection(words))
    ranked_documents.append((score, document))
ranked_documents.sort(reverse=True)

for score, document in ranked_documents:
    print(score, document)