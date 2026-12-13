import numpy as np

a = np.array([10, 30, 20, 50, 40])

result = np.maximum.accumulate(a)

print("Cumulative Maximum:", result)