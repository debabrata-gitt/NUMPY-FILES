import numpy as np

a = np.array([2, 4, 6, 8, 10])

result = np.all(a % 2 == 0)

print("All Even:", result)