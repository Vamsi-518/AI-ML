import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
documents = [
    "Python is used for AI development",
    "Machine learning learns from data",
    "Deep learning uses neural networks",
    "RAG retrieves external information"
]
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(documents)
data = {
    "documents": documents,
    "vectors": vectors,
    "vectorizer": vectorizer
}
with open("document_embeddings.pkl", "wb") as file:
    pickle.dump(data, file)
print("Document embeddings stored successfully.")
print("Number of documents:", len(documents))