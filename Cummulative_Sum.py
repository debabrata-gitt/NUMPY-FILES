import numpy as np

a = np.array([[1, 2, 3],
              [5, 7, 9]])

result = np.cumsum(a, axis=0)
print("Column-wise Cumulative Sum:")
print(result)