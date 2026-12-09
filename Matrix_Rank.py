import numpy as np

arr = np.array([[5, 6],
                [7, 8]])

result = np.linalg.matrix_rank(arr)

print("Matrix Rank:", result)