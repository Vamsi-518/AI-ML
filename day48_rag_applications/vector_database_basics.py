import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python programming language",
    "Machine learning algorithms",
    "Deep learning neural networks",
    "Artificial intelligence applications"
]
vectors = np.array([
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
    [1, 1, 0]
])
def search_vector(query_vector):
    scores = cosine_similarity(
        [query_vector],
        vectors
    )[0]
    ranked = np.argsort(scores)[::-1]
    for index in ranked:
        print(documents[index], round(scores[index], 3))
query_vector = [1, 0, 0]
search_vector(query_vector)