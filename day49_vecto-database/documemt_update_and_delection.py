
import chromadb
client = chromadb.PersistentClient(
    path="./update_database"
)
collection = client.get_or_create_collection(
    name="documents"
)
collection.upsert(
    ids=["1", "2"],
    documents=[
        "Python basics",
        "Machine learning basics"
    ],
    embeddings=[
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6]
    ]
)
print("Before update:")
print(collection.get())
collection.update(
    ids=["1"],
    documents=["Advanced Python programming"],
    embeddings=[[0.2, 0.3, 0.4]]
)
print("\nAfter update:")
print(collection.get())
collection.delete(ids=["2"])
print("\nAfter deletion:")
print(collection.get())
