#flatten means:- converting a multi-dimensional array into a one-dimensional array. It is a way to
#  collapse the dimensions of an array into a single dimension, which can be useful for various 
# operations and analyses.

#.ravel() - returns a flattened array as a view of the original array (does not create a copy)
#.flatten() - returns a flattened array as a copy of the original array (creates a new array)

import numpy as np
array = np.array([[1,2,3],
                    [4,5,6],
                    [7,8,9]]);
#using ravel() to flatten the array
flattened_array_ravel = array.ravel();
print("Flattened array using ravel():", flattened_array_ravel);
#using flatten() to flatten the array
flattened_array_flatten = array.flatten();
print("Flattened array using flatten():", flattened_array_flatten);
