"""
Question 5: NumPy Random Vector and Max Replacement

Steps:
1. Create a random vector of size 20 with floats between 1 and 20
2. Reshape the vector to 4x5 array
3. Find the maximum value in each row
4. Replace the maximum value in each row with 0 (no loops)
"""

import numpy as np  # Import NumPy library for array operations

# Step1 vector
vec = np.random.uniform(1, 20, 20)  # 20 random floats between 1 and 20
vec = np.round(vec, 2)  # Round each float to 2 decimal places
print("Original 1D vector:\n", vec)

# Step2 convert into 2D array
arr = vec.reshape(4, 5)  # Reshape vector to 4x5 2D array ( 4 rows, 5 columns)
print("\nReshaped 4x5 array:\n", arr)

# Step3 find max value in each row of 2d array
row_m = np.max(arr, axis=1)  # axis=1 means row-wise
print("\nMaximum value in each row:", row_m)

# Step4  replace the maximum value in each row with 0

# Step 4a: convert row max to a column vector to match array shape
row_m_col = row_m[:, None]  # shape becomes (4,1)
print("\nRow max reshaped as column vector:\n", row_m_col)

# Step 4b: create a boolean mask for row max
m = arr == row_m_col  # True where element is max in that row
print("\nBoolean mask for row max positions:\n", m)

# Step 4c: replace all True positions  with 0
arr[m] = 0
print("\nArray after replacing row max with 0:\n", arr)
