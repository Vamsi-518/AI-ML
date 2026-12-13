from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "Python programming language",
    "Machine learning algorithms",
    "Artificial intelligence systems",
    "Deep learning neural networks",
    "Natural language processing"
]
query = input("Enter search query: ")
vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])
similarities = cosine_similarity(
    query_vector,
    document_vectors
)[0]
for index in similarities.argsort()[::-1]:
    print(documents[index], "Score:", round(similarities[index], 3))