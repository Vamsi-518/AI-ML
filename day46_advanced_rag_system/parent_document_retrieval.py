documents = {
    "doc1": {
        "title": "Python Programming",
        "content": """
        Python is a high-level programming language.
        It supports object-oriented programming.
        Python is widely used in AI and automation.
        """
    },
    "doc2": {
        "title": "Machine Learning",
        "content": """
        Machine learning is part of AI.
        It learns patterns from data.
        It supports classification and prediction.
        """
    }
}
def create_chunks(content):
    sentences = content.strip().split(".")
    return [s.strip() for s in sentences if s.strip()]
chunks = {}
for doc_id, document in documents.items():
    chunks[doc_id] = create_chunks(document["content"])
query = input("Enter search query: ").lower()
print("\nRetrieved Parent Documents:")
for doc_id, child_chunks in chunks.items():
    for chunk in child_chunks:
        if query in chunk.lower():
            print("Title:", documents[doc_id]["title"])
            print("Parent Content:", documents[doc_id]["content"])
            break