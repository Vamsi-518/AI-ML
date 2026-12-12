retrieved_documents = [
    "Python is a programming language.",
    "Python is used in AI development.",
    "Machine learning uses data."
]
expected_keyword = "Python"
relevant = 0
for document in retrieved_documents:
    if expected_keyword.lower() in document.lower():
        relevant += 1
total = len(retrieved_documents)
precision = relevant / total
print("Relevant Documents:", relevant)
print("Total Documents:", total)
print("Precision:", round(precision, 2))