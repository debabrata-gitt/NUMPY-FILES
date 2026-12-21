import numpy as np
import math

a = np.array([1, 2, 3, 4, 5, 6, 7])

result = np.array([math.factorial(int(x)) for x in a])

print(result)