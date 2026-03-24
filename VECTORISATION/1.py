#vectorization:- it is the process of converting a scalar operation into a vector operation. 
# It allows you to perform operations on entire arrays or large chunks of data at once, rather than iter
#ating through individual elements. This can significantly improve the performance of your code, especially when working with large datasets.
# Vectorization is a key feature of NumPy and is one of the reasons why it is so efficient for numerical computations.

import numpy as np

arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([10, 20, 30, 40, 50])
# Vectorized addition
result = arr1 + arr2
print("Result of vectorized addition:", result)