
import numpy as np
import sys
class RAGMemoryOptimizer:
    def __init__(self):
        self.documents = []
    def add_documents(self, documents):
        self.documents.extend(documents)
    def estimate_memory(self, vectors):
        vectors = np.asarray(vectors, dtype=np.float32)
        return {
            "shape": vectors.shape,
            "memory_bytes": vectors.nbytes,
            "memory_kb": round(vectors.nbytes / 1024, 3)
        }
    def document_memory(self):
        return sum(
            sys.getsizeof(document)
            for document in self.documents
        )
if __name__ == "__main__":
    optimizer = RAGMemoryOptimizer()
    documents = [
        "Python programming",
        "Machine learning",
        "RAG optimization"
    ]
    optimizer.add_documents(documents)
    vectors = np.random.default_rng(42).random(
        (3, 100), dtype=np.float32
    )
    memory = optimizer.estimate_memory(vectors)
    print("Vector shape:", memory["shape"])
    print("Vector memory:", memory["memory_kb"], "KB")
    print("Document memory:", optimizer.document_memory(), "bytes")
    # Test cases
    assert memory["shape"] == (3, 100)
    assert memory["memory_bytes"] == 3 * 100 * 4
    assert optimizer.document_memory() > 0
    print("All test cases passed!")
