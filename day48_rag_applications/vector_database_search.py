import chromadb
client = chromadb.PersistentClient(
    path="./chroma_database"
)
collection = client.get_or_create_collection(
    name="rag_documents"
)
query = input("Enter search query: ")
results = collection.query(
    query_texts=[query],
    n_results=3
)
print("\nSearch Results:")
for document in results["documents"][0]:
    print(document)