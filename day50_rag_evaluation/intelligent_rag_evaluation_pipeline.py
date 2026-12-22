
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
class IntelligentRAGEvaluator:
    def __init__(self, documents):
        self.documents = documents
        self.vectorizer = TfidfVectorizer()
        self.document_vectors = (
            self.vectorizer.fit_transform(documents)
        )
    def retrieve(self, question, top_k=2):
        query_vector = self.vectorizer.transform(
            [question]
        )
        scores = cosine_similarity(
            query_vector,
            self.document_vectors
        )[0]
        ranking = scores.argsort()[::-1]
        results = []
        for index in ranking[:top_k]:
            if scores[index] > 0:
                results.append({
                    "document": self.documents[index],
                    "score": scores[index]
                })
        return results
    def build_context(self, results):
        return " ".join(
            item["document"] for item in results
        )
    def evaluate(self, question, expected, generated):
        results = self.retrieve(question)
        context = self.build_context(results)
        vectors = TfidfVectorizer().fit_transform(
            [expected, generated]
        )
        answer_score = cosine_similarity(
            vectors[0:1],
            vectors[1:2]
        )[0][0]
        context_score = 0
        if context:
            context_vectors = (
                TfidfVectorizer().fit_transform(
                    [question, context]
                )
            )
            context_score = cosine_similarity(
                context_vectors[0:1],
                context_vectors[1:2]
            )[0][0]
        return {
            "retrieved_documents": results,
            "context": context,
            "answer_similarity": answer_score,
            "context_relevance": context_score
        }
documents = [
    "Python is a popular programming language.",
    "Machine learning learns patterns from data.",
    "RAG combines retrieval with language generation.",
    "NumPy is used for numerical computing."
]
evaluator = IntelligentRAGEvaluator(docments)
question = "What is Python programming?"
expected = "Python is a programming language."
generated = "Python is a popular programming language."
result = evaluator.evaluate(
    question,
    expected,
    generated
)
print("INTELLIGENT RAG EVALUATION")
print("\nRetrieved Documents:")
for item in result["retrieved_documents"]:
    print("-", item["document"])
print("\nContext:", result["context"])
print(
    "Answer Similarity:",
    round(result["answer_similarity"], 3)
)
print(
    "Context Relevance:",
    round(result["context_relevance"], 3)
)
# Test cases
assert len(result["retrieved_documents"]) > 0
assert result["answer_similarity"] > 0.9
assert result["context_relevance"] > 0
print("\nAll test cases passed.")
