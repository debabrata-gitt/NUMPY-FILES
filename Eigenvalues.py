import numpy as np

a = np.array([[4, 1],
              [2, 3]])

result = np.linalg.eigvals(a)

print("Eigenvalues:", result)