import numpy as np

a = np.array([
    [11, 22, 33],
    [44, 55, 66],
    [77, 88, 99]
])

print("First column:")
print(a[:, 0])

print("\nLast row:")
print(a[-1])

print("\nSub-array:")
print(a[:2, 1:])