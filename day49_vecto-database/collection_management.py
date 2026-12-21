
import chromadb
client = chromadb.PersistentClient(
    path="./vector_database"
)
collection = client.get_or_create_collection(
    name="day49_documents"
)
collection.add(
    ids=["1", "2"],
    documents=[
        "Python is a programming language.",
        "Machine learning mis a branch of AI."
    ],
    embeddings=[
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6]
    ]
)
print("Collections:")
for item in client.list_collections():
    print(item.name)
print("Document count:", collection.count())
client.delete_collection("day49_documents")
print("Collection deleted successfully.")
