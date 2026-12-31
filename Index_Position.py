import numpy as np

a = np.array([40, 10, 30, 20])

result = np.argsort(a)

print("Sorted Index Positions:", result)
print("Sorted Array:", a[result])