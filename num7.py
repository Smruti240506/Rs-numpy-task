Python List vs NumPy Array

1. Python lists are slower for numerical computations.
   NumPy arrays are faster because they are optimized for mathematical operations.

2. Python lists require more memory.
   NumPy arrays use memory more efficiently.

3. Python lists can store different data types
   (e.g., int, float, string).
   NumPy arrays usually store elements of the same data type.

4. Mathematical operations on Python lists are limited.
   NumPy arrays support vectorized operations.

5. Python lists are part of Python's built-in library.
   NumPy arrays require importing the NumPy package.

Example:
for numpy we use
   import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print(a + b)

for python we use
   a = [1, 2, 3]
b = [4, 5, 6]

print(a + b)