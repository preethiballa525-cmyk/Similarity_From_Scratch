
import random
import timeit
import math
import numpy as np

from manual_similarity import dot_product as manual_dot
from manual_similarity import cosine_similarity as manual_cosine

from numpy_similarity import dot_product as numpy_dot
from numpy_similarity import cosine_similarity as numpy_cosine


# Generate test vectors
random.seed(42)

a = [random.random() for i in range(100000)]
b = [random.random() for i in range(100000)]

numpy_a = np.array(a)
numpy_b = np.array(b)


# Calculate results
manual_dot_result = manual_dot(a, b)
numpy_dot_result = numpy_dot(numpy_a, numpy_b)

manual_cosine_result = manual_cosine(a, b)
numpy_cosine_result = numpy_cosine(numpy_a, numpy_b)


# Compare numerical accuracy
print("NUMERICAL ACCURACY")

print("Manual Dot Product:", manual_dot_result)
print("NumPy Dot Product:", numpy_dot_result)

print("Dot Difference:",
      abs(manual_dot_result - numpy_dot_result))

print("\nManual Cosine:", manual_cosine_result)
print("NumPy Cosine:", numpy_cosine_result)

print("Cosine Difference:",
      abs(manual_cosine_result - numpy_cosine_result))


print("\nAccuracy Check:")

print("Dot Product:",
      math.isclose(manual_dot_result, numpy_dot_result,
                   rel_tol=1e-9))

print("Cosine Similarity:",
      math.isclose(manual_cosine_result, numpy_cosine_result,
                   rel_tol=1e-9))


# Measure execution time
def measure_time(function, *args):
    times = timeit.repeat(
        lambda: function(*args),
        repeat=5,
        number=5
    )

    return min(times) / 5


manual_dot_time = measure_time(manual_dot, a, b)
numpy_dot_time = measure_time(numpy_dot, numpy_a, numpy_b)

manual_cosine_time = measure_time(manual_cosine, a, b)
numpy_cosine_time = measure_time(numpy_cosine, numpy_a, numpy_b)


# Display timing results
print("\nEXECUTION TIME")

print("Manual Dot Product:", manual_dot_time)
print("NumPy Dot Product:", numpy_dot_time)

print("Manual Cosine:", manual_cosine_time)
print("NumPy Cosine:", numpy_cosine_time)


# Calculate speedup
print("\nSPEEDUP")

print("Dot Product:",
      manual_dot_time / numpy_dot_time, "times")

print("Cosine Similarity:",
      manual_cosine_time / numpy_cosine_time, "times")
