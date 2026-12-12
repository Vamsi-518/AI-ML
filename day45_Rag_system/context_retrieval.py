documents = [
    "Python is a programming language.",
    "Machine learning is a subset of AI.",
    "Deep learning uses neural networks."
]
question = "What is machine learning?"
matches = []
for document in documents:
    if "machine learning" in document.lower():
        matches.append(document)
print("Retrieved Context:")
for match in matches:
    print(match)