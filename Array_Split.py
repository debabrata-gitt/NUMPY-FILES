import numpy as np

a = np.array([10, 20, 30, 40, 50, 60])

result = np.split(a, 3)

print("Split Arrays:")
for part in result:
    print(part)