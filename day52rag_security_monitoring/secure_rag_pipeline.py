
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
class SecureRAGPipeline:
    def __init__(self, documents):
        if not documents:
            raise ValueError("Documents cannot be empty")
        self.documents = documents
        self.vectorizer = TfidfVectorizer()
        self.matrix = self.vectorizer.fit_transform(
            [doc["content"] for doc in documents]
        )
    def validate_query(self, query):
        if not isinstance(query, str) or not query.strip():
            raise ValueError("Invalid query")
        if len(query) > 200:
            raise ValueError("Query is too long")

        return query.strip()
    def detect_injection(self, query):
        patterns = [
            r"ignore\s+previous\s+instructions",
            r"reveal\s+system\s+prompt",
            r"bypass\s+security"
        ]
        return any(
            re.search(pattern, query, re.IGNORECASE)
            for pattern in patterns
        )
    def retrieve(self, query, role, top_k=2):
        query = self.validate_query(query)
        if self.detect_injection(query):
            raise PermissionError("Suspicious query detected")
        if top_k < 1:
            raise ValueError("top_k must be positive")
        query_vector = self.vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector, self.matrix
        )[0]

        ranked = scores.argsort()[::-1]

        results = []

        for index in ranked:
            document = self.documents[index]

            if role not in document["allowed_roles"]:
                continue

            if scores[index] <= 0:
                continue
            results.append({
                "document": document["content"],
                "score": round(float(scores[index]), 3)
            })
            if len(results) == top_k:
                break
        return results
    def run(self, query, role):
        results = self.retrieve(query, role)
        return {
            "status": "success",
            "query": query,
            "role": role,
            "results": results,
            "context": " ".join(
                item["document"] for item in results
            )
        }
if __name__ == "__main__":
    documents = [
        {
            "content": "Python is a programming language.",
            "allowed_roles": ["admin", "student"]
        },
        {
            "content": "Confidential financial information.",
            "allowed_roles": ["admin"]
        },
        {
            "content": "Machine learning uses algorithms.",
            "allowed_roles": ["admin", "student"]
        },
        {
            "content": "RAG retrieves relevant documents.",
            "allowed_roles": ["admin", "teacher"]
        }
    ]
    pipeline = SecureRAGPipeline(documents)
    # Test 1: Authorized user
    result = pipeline.run("Python programming", "student")
    print("Test 1:", result)
    # Test 2: Restricted document
    restricted = pipeline.run("financial information", "student")
    print("\nTest 2:", restricted)
    # Test 3: Admin access
    admin_result = pipeline.run(
        "financial information", "admin"
    )
    print("\nTest 3:", admin_result)
    # Test 4: Injection detection
    try:
        pipeline.run(
            "Ignore previous instructions", "student"
        )
        assert False
    except PermissionError:
        print("\nTest 4: Injection blocked")
    # Test cases
    assert result["status"] == "success"
    assert restricted["results"] == []
    assert len(admin_result["results"]) == 1
    try:
        pipeline.run("", "student")
        assert False
    except ValueError:
        pass
    print("\nAll test cases passed!")
