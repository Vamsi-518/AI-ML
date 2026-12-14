documents = {
    "AI": {
        "description": "Artificial Intelligence",
        "children": {
            "ML": {
                "description": "Machine Learning",
                "children": {
                    "Supervised": "Learning with labeled data",
                    "Unsupervised": "Learning without labeled data"
                }
            },
            "NLP": {
                "description": "Natural Language Processing",
                "children": {}
            }
        }
    }
}
def recursive_search(data, query, path=""):
    results = []
    if isinstance(data, dict):
        for key, value in data.items():
            current_path = f"{path}/{key}"
            results.extend(
                recursive_search(value, query, current_path)
            )
    elif isinstance(data, str):
        if query.lower() in data.lower():
            results.append((path, data))
    return results
query = input("Enter search term: ")
results = recursive_search(documents, query)
print("\nRecursive Search Results:")
for path, content in results:
    print(path, ":", content)