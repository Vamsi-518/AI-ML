
from concurrent.futures import ThreadPoolExecutor
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python is a programming language.",
    "RAG retrieves information from documents.",
    "Machine learning trains predictive models.",
    "Artificial intelligence builds intelligent systems."
]
vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)
def retrieve(query):
    query_vector = vectorizer.transform([query])
    scores = cosine_similarity(query_vector, document_vectors)[0]
    best_index = int(scores.argmax())
    return {
        "query": query,
        "document": documents[best_index],
        "score": round(float(scores[best_index]), 3)
    }
def parallel_retrieval(queries, workers=3):
    if workers < 1:
        raise ValueError("workers must be at least 1")
    with ThreadPoolExecutor(max_workers=workers) as executor:
        return list(executor.map(retrieve, queries))
if __name__ == "__main__":
    queries = [
        "Python language",
        "RAG retrieval",
        "Machine learning"
    ]
    results = parallel_retrieval(queries)
    for result in results:
        print("\nQuery:", result["query"])
        print("Document:", result["document"])
        print("Score:", result["score"])
    # Test cases
    assert len(results) == 3
    assert results[0]["query"] == queries[0]
    try:
        parallel_retrieval(queries, workers=0)
        assert False
    except ValueError:
        pass
    print("\nAll test cases passed!")
