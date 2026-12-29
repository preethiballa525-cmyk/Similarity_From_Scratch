
import math


def dot_product(vector_a, vector_b):
    """Calculate dot product using pure Python."""
    if len(vector_a) != len(vector_b):
        raise ValueError("Vectors must have equal lengths")

    result = 0

    for i in range(len(vector_a)):
        result += vector_a[i] * vector_b[i]

    return result


def cosine_similarity(vector_a, vector_b):
    """Calculate cosine similarity using pure Python."""
    dot = dot_product(vector_a, vector_b)

    magnitude_a = math.sqrt(sum(x * x for x in vector_a))
    magnitude_b = math.sqrt(sum(x * x for x in vector_b))

    if magnitude_a == 0 or magnitude_b == 0:
        return 0.0

    return dot / (magnitude_a * magnitude_b)


if __name__ == "__main__":
    a = [2, 3, 4]
    b = [1, 2, 3]

    print("Dot Product:", dot_product(a, b))
    print("Cosine Similarity:", cosine_similarity(a, b))

    print("\nZero Vector Test:")
    print(cosine_similarity([0, 0], [1, 2]))

    print("\nDifferent Length Test:")
    try:
        print(dot_product([1, 2], [1, 2, 3]))
    except ValueError as error:
        print(error)
