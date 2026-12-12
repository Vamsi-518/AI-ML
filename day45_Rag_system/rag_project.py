from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python is a popular programming language.",
    "Python is used in artificial intelligence.",
    "Machine learning allows computers to learn from data.",
    "Deep learning uses artificial neural networks.",
    "Natural language processing helps computers understand text.",
    "NumPy is used for numerical computing.",
    "Pandas is used for data analysis."
]
vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)
def rag_answer(question):
    question_vector = vectorizer.transform([question])
    scores = cosine_similarity(
        question_vector,
        document_vectors
    )[0]
    top_indices = scores.argsort()[::-1][:3]
    retrieved = [
        documents[index]
        for index in top_indices
        if scores[index] > 0
    ]
    if not retrieved:
        return "No relevant information found."
    return "\n".join(retrieved)
while True:
    question = input("\nAsk your question (exit to stop): ")
    if question.lower() == "exit":
        print("RAG system closed.")
        break
    answer = rag_answer(question)
    print("\nRetrieved Answer:")
    print(answer)