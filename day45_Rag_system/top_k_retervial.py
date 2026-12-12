from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python programming language",
    "Python for artificial intelligence",
    "Machine learning algorithms",
    "Deep learning neural networks",
    "Python data science"
]
question = "Python AI programming"
vectorizer = TfidfVectorizer()
doc_vectors = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([question])
scores = cosine_similarity(query_vector, doc_vectors)[0]
top_k = 3
top_indices = scores.argsort()[::-1][:top_k]
for index in top_indices:
    if scores[index] > 0:
        print(documents[index], scores[index])