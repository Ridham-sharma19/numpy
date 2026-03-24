#append:- it is used to add elements to the end of an array. It does not modify
#  the original array but returns a new array with the added elements.
import numpy as np
array = np.array([1, 2, 3, 4, 5])
new_array = np.append(array, [6, 7, 8])
print("Original array:", array)
print("New array after appending:", new_array)