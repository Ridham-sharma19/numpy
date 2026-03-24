import numpy as np

#np.zeros(shape) - creates an array filled with zeros
#np.ones(shape) - creates an array filled with ones
#np.full(shape, value) - creates an array filled with a specified value

# zeros_array = np.zeros((3, 3))
# print("Array of zeros:\n", zeros_array)
# ones_array = np.ones((2, 4))
# print("Array of ones:\n", ones_array)
# full_array = np.full((2, 3), 7)
# print("Array filled with 7:\n", full_array)


#creating sequence of numbers

#np.arange(start, stop, step) - creates an array with a sequence of numbers

arr = np.arange(0, 10, 2)
print("Array with a sequence of numbers:\n", arr)