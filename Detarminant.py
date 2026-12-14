import numpy as np

a = np.array([[4, 2],
              [3, 1]])

result = np.linalg.det(a)

print("Determinant:", round(result))