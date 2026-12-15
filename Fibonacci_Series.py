import numpy as np

n = 10

a = np.zeros(n, dtype=int)

a[0] = 0
a[1] = 1

for i in range(2, n):
    a[i] = a[i-1] + a[i-2]

print("Fibonacci Series:", a)