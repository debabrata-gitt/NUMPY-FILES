import numpy as np

a = np.array([10, 20, 30, 40])
b = np.array([20, 40, 60, 80])

result = np.cov(a, b)

print("Covariance Matrix:")
print(result)