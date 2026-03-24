# aggregation frunctions are used to perform operations on the entire array and return a single value as a result.
#  These functions are useful for summarizing data and extracting meaningful insights from it. Some common 
# aggregation functions in NumPy include:

import numpy as np
array = np.array([[1,2,3],
                    [4,5,6],
                    [7,8,9]]);
print("Original array:\n", array);
#1. sum() - calculates the sum of all elements in the array
print("Sum of all elements:", array.sum());
#2. mean() - calculates the average of all elements in the array
print("Mean of all elements:", array.mean());
#3. min() - finds the minimum value in the array
print("Minimum value in the array:", array.min());
#4. max() - finds the maximum value in the array
print("Maximum value in the array:", array.max());
#5. std() - calculates the standard deviation of the elements in the array
print("Standard deviation of the array:", array.std());
#6. var() - calculates the variance of the elements in the array
print("Variance of the array:", array.var());
