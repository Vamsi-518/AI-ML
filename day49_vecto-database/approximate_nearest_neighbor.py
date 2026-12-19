
import numpy as np
from sklearn.neighbors import NearestNeighbors
np.random.seed(42)
documents = np.random.rand(100, 10)
query = np.random.rand(1, 10)
model = NearestNeighbors(
    n_neighbors=5,
    algorithm="ball_tree"
)
model.fit(documents)
distances, indices = model.kneighbors(query)
print("Nearest Neighbour Search")
for index, distance in zip(indices[0], distances[0]):
    print(
        "Document Index:", index,
        "| Distance:", round(distance, 4)
    )
print("\nSearch completed.")
