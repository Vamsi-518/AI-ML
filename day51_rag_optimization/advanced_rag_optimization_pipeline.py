
import re
import time
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
class AdvancedRAGPipeline:
    def __init__(self, documents):
        if not documents:
            raise ValueError("Documents cannot be empty")
        self.documents = documents
        self.vectorizer = TfidfVectorizer()
        self.document_vectors = self.vectorizer.fit_transform(documents)
    def optimize_query(self, query):
        query = query.lower().strip()
        query = re.sub(r"[^a-z0-9\s]", " ", query)
        return " ".join(query.split())
    def retrieve(self, query, top_k=2):
        if top_k < 1:
            raise ValueError("top_k must be positive")
        optimized_query = self.optimize_query(query)
        query_vector = self.vectorizer.transform([optimized_query])
        scores = cosine_similarity(
            query_vector, self.document_vectors
        )[0]
        indexes = scores.argsort()[::-1][:top_k]
        return [
            {
                "document": self.documents[i],
                "score": round(float(scores[i]), 3)
            }
            for i in indexes
        ]
    def run(self, query, top_k=2):
        start = time.perf_counter()
        results = self.retrieve(query, top_k)
        context = " ".join(
            item["document"] for item in results
        )
        elapsed = time.perf_counter() - start
        return {
            "original_query": query,
            "optimized_query": self.optimize_query(query),
            "retrieved_documents": results,
            "context": context,
            "latency_seconds": round(elapsed, 6)
        }
if __name__ == "__main__":
    documents = [
        "Python is a popular programming language.",
        "Machine learning uses data and algorithms.",
        "RAG retrieves relevant information from documents.",
        "Vector search finds similar text using similarity scores.",
        "Natural language processing works with human language."
    ]
    pipeline = AdvancedRAGPipeline(documents)
    query = "Please explain RAG document retrieval!"
    result = pipeline.run(query, top_k=3)
    print("Original query:", result["original_query"])
    print("Optimized query:", result["optimized_query"])
    print("\nRetrieved documents:")
    for item in result["retrieved_documents"]:
        print(item["document"], "| Score:", item["score"])
    print("\nCombined context:", result["context"])
    print("Latency:", result["latency_seconds"], "seconds")
    # Test cases
    assert result["optimized_query"] == "please explain rag document retrieval"
    assert len(result["retrieved_documents"]) == 3
    assert result["context"]
    assert result["latency_seconds"] >= 0
    try:
        pipeline.run("RAG", top_k=0)
        assert False
    except ValueError:
        pass
    print("\nAll test cases passed!")
