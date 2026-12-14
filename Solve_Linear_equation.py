import numpy as np

A = np.array([[1, 1],
              [2, 1]])

B = np.array([5, 8])

result = np.linalg.solve(A, B)

print("Values of x and y:", result)