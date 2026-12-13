from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "Python is used for artificial intelligence",
    "Machine learning predicts future results",
    "Deep learning uses neural networks",
    "RAG retrieves relevant information",
    "Python supports data science"
]
query = input("Enter query: ")
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])
semantic_scores = cosine_similarity(
    query_vector, matrix
)[0]
query_words = set(query.lower().split())
hybrid_scores = []
for i, document in enumerate(documents):
    keyword_score = len(
        query_words.intersection(document.lower().split())
    )
    final_score = (
        0.5 * semantic_scores[i] +
        0.5 * keyword_score / max(len(query_words), 1)
    )
    hybrid_scores.append((document, final_score))
hybrid_scores.sort(key=lambda x: x[1], reverse=True)
for document, score in hybrid_scores:
    print(document, round(score, 3))