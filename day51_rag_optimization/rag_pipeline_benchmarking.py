
import time
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python programming language",
    "Machine learning algorithms",
    "Deep learning neural networks",
    "RAG document retrieval",
    "Natural language processing",
    "Vector database optimization",
    "Artificial intelligence applications"
]
vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)
def benchmark_retrieval(query, top_k):
    start = time.perf_counter()
    query_vector = vectorizer.transform([query])
    scores = cosine_similarity(query_vector, document_vectors)[0]
    indexes = scores.argsort()[::-1][:top_k]
    elapsed = time.perf_counter() - start
    return indexes.tolist(), elapsed
if __name__ == "__main__":
    query = "Python machine learning"
    for top_k in [1, 2, 3, 5]:
        indexes, elapsed = benchmark_retrieval(query, top_k)
        print("\nTop K:", top_k)
        print("Retrieved documents:")
        for index in indexes:
            print("-", documents[index])
        print("Execution time:", round(elapsed, 6), "seconds")
    # Test cases
    indexes, elapsed = benchmark_retrieval(query, 3)
    assert len(indexes) == 3
    assert elapsed >= 0
    print("\nAll test cases passed!")
