documents = [
    "Python is a programming language.",
    "Machine learning is a branch of artificial intelligence.",
    "Deep learning uses neural networks.",
    "RAG retrieves external information to support responses.",
    "Natural language processing works with human language."
]
def retrieve_documents(query):
    query_words = set(query.lower().split())
    results = []
    for document in documents:
        words = set(document.lower().split())
        score = len(query_words.intersection(words))
        if score > 0:
            results.append((document, score))
    results.sort(key=lambda x: x[1], reverse=True)
    return results[:3]
def build_context(results):
    return "\n".join(
        document for document, score in results
    )
def generate_answer(context):
    if not context:
        return "No relevant information found."
    return (
        "Based on available documents:\n" +
        context
    )
def rag_pipeline(query):
    results = retrieve_documents(query)
    context = build_context(results)
    answer = generate_answer(context)
    return answer
while True:
    query = input("\nAsk a question (exit to stop): ")
    if query.lower() == "exit":
        break
    response = rag_pipeline(query)
    print("\nRAG Response:")
    print(response)