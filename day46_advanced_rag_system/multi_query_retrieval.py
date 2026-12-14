documents = [
    "Python is popular for AI development.",
    "Machine learning learns from data.",
    "Deep learning uses multiple neural network layers.",
    "RAG combines external knowledge with language models.",
    "NLP processes human language."
]

queries = [
    "Python AI",
    "machine learning data",
    "RAG language models"
]
def multi_query_search(queries, documents):
    retrieved = set()
    for query in queries:
        words = set(query.lower().split())
        for document in documents:
            doc_words = set(document.lower().split())
            if words.intersection(doc_words):
                retrieved.add(document)
    return retrieved
results = multi_query_search(queries, documents)
print("Retrieved Documents:")
for document in results:
    print(document)