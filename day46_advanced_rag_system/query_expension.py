synonyms = {
    "ai": ["artificial intelligence", "machine intelligence"],
    "ml": ["machine learning", "predictive modeling"],
    "rag": ["retrieval augmented generation", "document retrieval"],
    "python": ["python programming", "python language"]
}

def expand_query(query):
    words = query.lower().split()
    expanded = [query]
    for word in words:
        if word in synonyms:
            expanded.extend(synonyms[word])
    return expanded

query = input("Enter query: ")
results = expand_query(query)
print("\nExpanded Queries:")
for item in results:
    print(item)