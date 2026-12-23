
import time
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python is a popular programming language.",
    "Machine learning uses data to make predictions.",
    "RAG combines document retrieval with language generation.",
    "Vector search finds similar documents."
]
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(documents)
def retrieve_documents(query, top_k=2):
    start = time.perf_counter()
    query_vector = vectorizer.transform([query])
    scores = cosine_similarity(query_vector, matrix)[0]
    indexes = scores.argsort()[::-1][:top_k]
    results = [(documents[i], round(float(scores[i]), 3))
               for i in indexes]
    elapsed = time.perf_counter() - start
    return results, elapsed
if __name__ == "__main__":
    test_query = "How does RAG retrieve information?"
    results, latency = retrieve_documents(test_query)
    print("Query:", test_query)
    print("\nRetrieved documents:")
    for document, score in results:
        print(document, "| Score:", score)
    print("\nRetrieval latency:", round(latency, 6), "seconds")
    # Test cases
    assert len(results) == 2
    assert latency >= 0
    print("All test cases passed!")
