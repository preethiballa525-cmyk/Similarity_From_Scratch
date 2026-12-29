import numpy as np


def dot_product(a, b):
    return np.dot(a, b)


def cosine_similarity(a, b):
    dot = np.dot(a, b)

    magnitude_a = np.linalg.norm(a)
    magnitude_b = np.linalg.norm(b)

    if magnitude_a == 0 or magnitude_b == 0:
        return 0

    return dot / (magnitude_a * magnitude_b)


a = np.array([2, 3, 4])
b = np.array([1, 2, 3])

print("Dot Product:", dot_product(a, b))
print("Cosine Similarity:", cosine_similarity(a, b))