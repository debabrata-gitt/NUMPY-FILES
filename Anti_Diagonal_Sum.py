import numpy as np

a = np.array([[1, 2, 3],
              [4, 5, 6],
              [8, 9, 10]])

result = np.trace(np.fliplr(a))

print("Anti-Diagonal Sum:", result)