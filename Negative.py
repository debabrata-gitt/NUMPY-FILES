import numpy as np

a = np.array([10, 20, -5, 40])

result = np.any(a < 0)

print("Contains Negative:", result)