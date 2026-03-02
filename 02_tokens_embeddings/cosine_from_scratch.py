import numpy as np

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Example
v1 = np.array([1, 2, 3])
v2 = np.array([2, 3, 4])
print("Cosine similarity:", cosine_similarity(v1, v2))
