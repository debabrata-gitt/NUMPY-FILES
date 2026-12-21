import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6]])

result = np.cumsum(a, axis=0)

print("Column-wise Cumulative Sum:")
print(result)