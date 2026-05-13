import numpy as np

# Create arrays
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([5, 6, 7, 8])

print("Array 1:", arr1)
print("Array 2:", arr2)

# Addition
print("Addition:", arr1 + arr2)

# Subtraction
print("Subtraction:", arr1 - arr2)

# Multiplication
print("Multiplication:", arr1 * arr2)

# Division
print("Division:", arr1 / arr2)

# Square
print("Square of arr1:", arr1 ** 2)

# Maximum and Minimum
print("Maximum:", arr1.max())
print("Minimum:", arr1.min())

# Sum and Mean
print("Sum:", arr1.sum())
print("Mean:", arr1.mean())

# Reshape
arr3 = np.array([1, 2, 3, 4, 5, 6])
print("Reshaped Array:\n", arr3.reshape(2, 3))