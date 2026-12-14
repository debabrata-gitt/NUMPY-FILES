import numpy as np

a = np.array([[4, 7],
              [2, 6]])

result = np.linalg.inv(a)

print("Inverse Matrix:")
print(result)