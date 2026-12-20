
import chromadb
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python is a popular programming language.",
    "Machine learning helps computers learn from data.",
    "ChromaDB stores and retrieves vector embeddings.",
    "RAG combines document retrieval with answer generation."
]
vectorizer = TfidfVectorizer()
document_vectors = vectorizer.fit_transform(documents)
client = chromadb.PersistentClient(
    path="./optimized_rag_database"
)
collection = client.get_or_create_collection(
    name="rag_documents"
)
collection.upsert(
    ids=["1", "2", "3", "4"],
    documents=documents,
    embeddings=document_vectors.toarray().tolist()
)
question = input("Ask a question: ")
query_vector = vectorizer.transform([question]).toarray()
results = collection.query(
    query_embeddings=query_vector.tolist(),
    n_results=2
)
retrieved_documents = results["documents"][0]
print("\nRetrieved Context:")
for document in retrieved_documents:
    print("-", document)
print("\nRAG Answer:")
answer = " ".join(retrieved_documents)
print(answer)
