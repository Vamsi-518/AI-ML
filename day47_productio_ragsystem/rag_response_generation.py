documents = [
    "Python is a high-level programming language.",
    "Machine learning enables computers to learn from data.",
    "Deep learning uses artificial neural networks.",
    "RAG combines information retrieval with text generation."
]
def retrieve_context(query):
    query_words = set(query.lower().split())
    results = []
    for document in documents:
        words = set(document.lower().split())
        score = len(query_words.intersection(words))
        if score > 0:
            results.append((document, score))
    results.sort(key=lambda x: x[1], reverse=True)
    return [item[0] for item in results[:3]]
def generate_response(query):
    context = retrieve_context(query)
    if not context:
        return "No relevant information available."
    response = "Based on the retrieved information:\n"
    for document in context:
        response += "- " + document + "\n"
    return response
question = input("Ask your question: ")
print("\nGenerated Response:")
print(generate_response(question))