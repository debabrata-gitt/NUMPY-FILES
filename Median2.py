import numpy as np

a = np.array([[10, 30, 20],
              [60, 40, 50]])

result = np.median(a, axis=1)

print("Row Median:", result)