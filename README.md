# Similarity from Scratch

## 1. About the Project

In this project, I implemented Dot Product and Cosine Similarity in two ways: using normal Python and using NumPy.

I also compared both methods to check whether they give the same results and which one takes less time. Finally, I created a small recommendation system to find users with similar interests.

## 2. Tools Used

- Python
- NumPy
- Math module
- Timeit module

## 3. Files in the Project

- `manual_similarity.py` – Contains the dot product and cosine similarity calculations using Python.
- `numpy_similarity.py` – Performs the same calculations using NumPy.
- `comparison.py` – Checks the results and compares execution time.
- `recommendation.py` – Finds similar users and suggests items.
- `README.md` – Contains the project details.

## 4. Manual Implementation

First, I calculated the dot product using Python lists and a for loop.

For cosine similarity, I used the dot product and calculated the magnitude of both vectors.

I also checked what happens when a vector contains only zeros and when two vectors have different lengths.

## 5. NumPy Implementation

Next, I performed the same calculations using NumPy.

I used `np.dot()` to calculate the dot product and `np.linalg.norm()` to find the magnitude of a vector.

This made the calculations shorter and easier compared to the manual method.

## 6. Comparison

After completing both implementations, I compared their outputs to check whether the results matched.

I used the `timeit` module to measure how much time each method takes.

Both implementations produced almost identical results. The accuracy checks for dot product and cosine similarity returned `True`.

### Execution Time Results

I tested both implementations using vectors containing 100,000 values.

| Operation | Manual Python | NumPy |
|---|---:|---:|
| Dot Product | 0.003266 sec | 0.000089 sec |
| Cosine Similarity | 0.008764 sec | 0.000559 sec |

NumPy was approximately 36.75 times faster for dot product and 15.68 times faster for cosine similarity.

Both implementations produced almost identical results. This shows that NumPy is more efficient for calculations involving large vectors. Execution times may vary depending on the system and test run.

## 7. Recommendation System

For the recommendation part, I created a small dataset containing different users and their ratings for items.

I selected one user and calculated the dot product between that user and the other users.

Based on the scores, I sorted the users and selected the top similar users.

Finally, I suggested items that the selected user had not rated but that similar users had rated positively.

## 8. How to Run the Project

First, install NumPy:

`python -m pip install numpy`

Run the files one by one:

`python manual_similarity.py`

`python numpy_similarity.py`

`python comparison.py`

`python recommendation.py`

## 9. What I Learned

Through this project, I understood how dot product and cosine similarity work and how they can be calculated using Python and NumPy.

I also learned how to compare the execution time of two implementations and how similarity scores can be used in a simple recommendation system.