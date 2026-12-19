
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python programming language",
    "Machine learning algorithms",
    "Deep learning neural networks",
    "Database management systems",
    "Artificial intelligence applications"
]
vectors = np.array([
    [0.9, 0.1, 0.2],
    [0.2, 0.9, 0.1],
    [0.1, 0.8, 0.7],
    [0.1, 0.2, 0.9],
    [0.8, 0.7, 0.2]
])
query = np.array([[0.85, 0.15, 0.2]])
scores = cosine_similarity(query, vectors)[0]
top_results = np.argsort(scores)[::-1][:3]
print("Top 3 Search Results")
for index in top_results:
    print("\nDocument:", documents[index])
    print("Similarity:", round(scores[index], 4))
