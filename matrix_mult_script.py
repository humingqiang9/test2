import numpy as np

# Create two random matrices
A = np.random.rand(3, 4)
B = np.random.rand(4, 3)

print("Matrix A:")
print(A)
print("\nMatrix B:")
print(B)

# Perform matrix multiplication
C = np.dot(A, B)

print("\nResult of A × B:")
print(C)

# Let's also try element-wise multiplication for comparison
D = A[:, :3] * B[:3, :]  # Making sure dimensions match for element-wise

print("\nElement-wise multiplication (first 3 columns of A and first 3 rows of B):")
print(D)