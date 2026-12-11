from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "Python is a programming language",
    "Python is used for AI",
    "Cars are used for transportation"
]
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(documents)
similarity = cosine_similarity(vectors)
print("Similarity Matrix:")
print(similarity)