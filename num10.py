import numpy as np

a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print("Shape:", a.shape)
print("Size:", a.size)
print("Dimensions:", a.ndim)
print("Data Type:", a.dtype)

b = a.astype(float)

print("\nArray after datatype change:")
print(b)
print("New Data Type:", b.dtype)