documents = [
    {
        "content": "Python supports machine learning.",
        "context": "Programming"
    },
    {
        "content": "Neural networks are used in deep learning.",
        "context": "Artificial Intelligence"
    },
    {
        "content": "SQL manages relational databases.",
        "context": "Database"
    }
]
def contextual_search(query, documents):
    results = []
    query = query.lower()
    for document in documents:
        combined_text = (
            document["content"] + " " +
            document["context"]
        ).lower()
        if any(word in combined_text for word in query.split()):
            results.append(document)
    return results
query = input("Enter search query: ")
results = contextual_search(query, documents)
print("\nContextual Search Results:")
for result in results:
    print("Content:", result["content"])
    print("Context:", result["context"])