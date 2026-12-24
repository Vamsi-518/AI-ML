
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
class BatchRetriever:
    def __init__(self, documents):
        self.documents = documents
        self.vectorizer = TfidfVectorizer()
        self.document_vectors = self.vectorizer.fit_transform(documents)
    def retrieve_batch(self, queries, top_k=2):
        if top_k <= 0:
            raise ValueError("top_k must be positive")
        query_vectors = self.vectorizer.transform(queries)
        similarity = cosine_similarity(
            query_vectors, self.document_vectors
        )
        results = {}
        for row, query in enumerate(queries):
            indexes = similarity[row].argsort()[::-1][:top_k]
            results[query] = [
                (self.documents[i], round(float(similarity[row][i]), 3))
                for i in indexes
            ]
        return results
if __name__ == "__main__":
    documents = [
        "Python is used for programming.",
        "Machine learning uses algorithms.",
        "RAG retrieves relevant documents.",
        "Deep learning uses neural networks."
    ]
    queries = [
        "Python programming",
        "Machine learning algorithms",
        "RAG document retrieval"
    ]
    retriever = BatchRetriever(documents)
    results = retriever.retrieve_batch(queries)
    for query, documents_found in results.items():
        print("\nQuery:", query)
        for document, score in documents_found:
            print(document, "| Score:", score)
    # Test cases
    assert len(results) == 3
    assert all(len(items) == 2 for items in results.values())
    print("\nAll test cases passed!")
