import numpy as np

a = np.array([50, 30, 40, 20, 10])

result = np.minimum.accumulate(a)

print("Cumulative Minimum:", result)