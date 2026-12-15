import numpy as np

a = np.array([10, 20, 30, 40])
b = np.array([20, 40, 60, 80])

result = np.corrcoef(a, b)

print("Correlation Matrix:")
print(result)