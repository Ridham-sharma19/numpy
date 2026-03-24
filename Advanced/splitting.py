#splitting:- it is used to split an array into multiple sub-arrays. 
# It does not modify the original array but returns a list of sub-arrays.
import numpy as np
array = np.array([1, 2, 3, 4, 5, 6])
# Splitting the array into 3 sub-arrays
sub_arrays = np.array_split(array, 3)
print("Original array:", array)
print("Sub-arrays after splitting:", sub_arrays)