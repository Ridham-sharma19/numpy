#deleting from 2d array
import numpy as np
array = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])
#deleting the second row (index 1)
new_array = np.delete(array, 1, axis=0)
print("Original array:\n", array)
print("New array after deleting the second row:\n", new_array)

#deleting the second column (index 1)
new_array_col = np.delete(array, 1, axis=1)
print("New array after deleting the second column:\n", new_array_col)

#deleting specific element (row 0, column 1)
new_array_element = np.delete(array, (0, 1), axis=0)
print("New array after deleting the element at row 0, column 1:\n", new_array_element)
