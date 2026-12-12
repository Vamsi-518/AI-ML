from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python is a programming language",
    "Machine learning learns from data",
    "Artificial intelligence makes smart machines"
]
question = "What is Python?"
vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)
question_vector = vectorizer.transform([question])
scores = cosine_similarity(
    question_vector,
    document_vectors
)[0]
for index in scores.argsort()[::-1]:
    print(documents[index], "Score:", round(scores[index], 3))