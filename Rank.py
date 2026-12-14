import numpy as np

a = np.array([[1, 2],
              [2, 4]])

result = np.linalg.matrix_rank(a)

print("Matrix Rank:", result)