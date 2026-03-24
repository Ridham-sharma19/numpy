#delete:- it is used to remove elements from an array. 
# It does not modify the original array but returns a new array with the specified elements removed.

import numpy as np
array = np.array([1, 2, 3, 4, 5])
# Deleting the element at index 2 (which is the value 3)
new_array = np.delete(array, 2)
print("Original array:", array)
print("New array after deletion:", new_array)

#now deleting multiple elements at once

# Deleting the elements at indices 1 and 3 (which are the values 2 and 4)
new_array_multiple = np.delete(array, [1, 3])
print("New array after deleting multiple elements:", new_array_multiple)

#