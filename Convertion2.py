import numpy as np

a = np.array([10, 20, 30])

result = a.reshape(1, -1)

print("Row Array:")
print(result)