import numpy as np
from sklearn.neighbors import NearestNeighbors
documents = np.array([
    [1, 2, 3],
    [2, 3, 4],
    [5, 6, 7],
    [1, 1, 2],
    [8, 9, 10]
])
query = np.array([[2, 3, 4]])
algorithms = ["brute", "kd_tree", "ball_tree"]
for algorithm in algorithms:
    model = NearestNeighbors(
        n_neighbors=2,
        algorithm=algorithm
    )
    model.fit(documents)
    distances, indices = model.kneighbors(query)
    print("\nAlgorithm:", algorithm)
    print("Nearest indexes:", indices[0])
    print("Distances:", distances[0])
