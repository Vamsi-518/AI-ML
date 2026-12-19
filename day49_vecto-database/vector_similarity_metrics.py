import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
vector1 = np.array([1, 2, 3])
vector2 = np.array([2, 3, 4])
cosine = cosine_similarity(
    [vector1], [vector2]
)[0][0]
euclidean = np.linalg.norm(vector1 - vector2)
dot_product = np.dot(vector1, vector2)
print("Vector 1:", vector1)
print("Vector 2:", vector2)
print("\nCosine Similarity:", round(cosine, 4))
print("Euclidean Distance:", round(euclidean, 4))
print("Dot Product:", dot_product)
