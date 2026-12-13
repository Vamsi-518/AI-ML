replacements = {
    "whats": "what is",
    "dont": "do not",
    "ml": "machine learning",
    "ai": "artificial intelligence",
    "rag": "retrieval augmented generation"
}
def rewrite_query(query):
    words = query.lower().split()
    rewritten = []

    for word in words:
        rewritten.append(
            replacements.get(word, word)
        )
    return " ".join(rewritten)
query = input("Enter your query: ")
result = rewrite_query(query)
print("\nOriginal Query:", query)
print("Rewritten Query:", result)