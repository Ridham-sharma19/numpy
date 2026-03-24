#reshaping means:- changing the shape of the array without changing its data.
#  It allows you to rearrange the elements of an array into a different shape, which can be useful for v
# arious operations and analyses.
#reshape only possible if dimensions are compatible with the total number of elements in the array.

import numpy as np
array = np.array([1,2,3,4,5,6]);
print("Original array:", array);
#reshaping the array to 2 rows and 3 columns
reshaped_array = array.reshape(2,3);
print("Reshaped array:\n", reshaped_array);

