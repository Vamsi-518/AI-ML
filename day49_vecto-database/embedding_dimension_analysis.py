
import numpy as np
documents = [
    "Python programming",
    "Machine learning",
    "Artificial intelligence"
]
np.random.seed(42)
for document in documents:
    embedding = np.random.rand(128)
    print("\nDocument:", document)
    print("Embedding dimensions:", embedding.shape)
    print("Vector length:", len(embedding))
    print("Storage:", embedding.nbytes, "bytes")
