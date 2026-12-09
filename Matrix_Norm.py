import numpy as np

arr = np.array([[1, 2],
                [0, 0]])

result = np.linalg.norm(arr)

print("Matrix Norm:", result)