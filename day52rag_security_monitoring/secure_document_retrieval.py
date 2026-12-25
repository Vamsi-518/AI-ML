
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
class SecureDocumentRetrieval:
    def __init__(self):
        self.documents = [
            {
                "id": 1,
                "content": "Python is a programming language.",
                "roles": ["admin", "student"]
            },
            {
                "id": 2,
                "content": "Confidential financial information.",
                "roles": ["admin"]
            },
            {
                "id": 3,
                "content": "Machine learning uses algorithms.",
                "roles": ["admin", "student"]
            }
        ]
        self.vectorizer = TfidfVectorizer()
        self.matrix = self.vectorizer.fit_transform(
            [doc["content"] for doc in self.documents]
        )
    def retrieve(self, query, user_role, top_k=2):
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Query cannot be empty")
        if top_k < 1:
            raise ValueError("top_k must be positive")
        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.matrix)[0]
        ranked = scores.argsort()[::-1]
        results = []
        for index in ranked:
            document = self.documents[index]
            if user_role in document["roles"] and scores[index] > 0:
                results.append({
                    "id": document["id"],
                    "content": document["content"],
                    "score": round(float(scores[index]), 3)
                })
            if len(results) == top_k:
                break
        return results
if __name__ == "__main__":
    retriever = SecureDocumentRetrieval()
    print("Student retrieval:")
    student_results = retriever.retrieve(
        "financial information Python", "student"
    )
    for result in student_results:
        print(result)
    print("\nAdmin retrieval:")
    admin_results = retriever.retrieve(
        "financial information Python", "admin"
    )
    for result in admin_results:
        print(result)
    # Test cases
    assert all(item["id"] != 2 for item in student_results)
    assert any(item["id"] == 2 for item in admin_results)
    assert retriever.retrieve("unknown topic", "student") == []
    try:
        retriever.retrieve("", "student")
        assert False
    except ValueError:
        pass
    print("\nAll test cases passed!")
