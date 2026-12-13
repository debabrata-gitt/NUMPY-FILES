import numpy as np

a = np.array([[10, 20, 30]])

result = np.squeeze(a)

print("Original Shape:", a.shape)
print("New Array:", result)
print("New Shape:", result.shape)