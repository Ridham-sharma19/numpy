#concate:- it is used to join two or more arrays along a specified axis. 
# It does not modify the original arrays but returns a new array that is the result of concatenation.

import numpy as np
array1 = np.array([[1, 2], [3, 4]])
array2 = np.array([[5, 6], [7, 8]])
# Concatenating along axis 0 (vertical concatenation)
concatenated_array_axis0 = np.concatenate((array1, array2), axis=1
)
print("Concatenated array along axis 0:\n", concatenated_array_axis0)