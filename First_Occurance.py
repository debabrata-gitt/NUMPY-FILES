import numpy as np

a = np.array([10, 20, 30, 20, 40])

result = np.where(a == 20)[0][0]

print("First Index of 20:", result)