import numpy as np

a = np.array([[10, 20, 30],
              [60, 70, 80]])

result = np.sum(a, axis=1)

print("Row Sums:", result)