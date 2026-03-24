#insert:-it means to insert values into an array at a specific index or position. The numpy library pro
# vides the np.insert() function to perform this operation.

"""
np,insert(arr, index, values, axis=None)
arr: The input array into which values are to be inserted.
index:- The index or indices before which values are to be inserted. It can be a single integer or an array of integers.
values:- The values to be inserted into the array. It can be a single value or an
array of values.
axis:- The axis along which to insert the values. If None, the input array is flattened before insertion. If an inte
ger, it specifies the axis along which to insert the values.


"""
# import numpy as np
# array = np.array([1, 2, 3, 4, 5])

# new_array = np.insert(array, 2, 10)
# print("Array after inserting a single value:", new_array)


#inserting in 2D array
import numpy as np
array = np.array([[1, 2, 3],
                    [4, 5, 6],
                    [7, 8, 9]])
new_array = np.insert(array, 1, [10, 11, 12], axis=0)
print("Array after inserting a new row:", new_array)
print("####################################")
new_array = np.insert(array, 2, [13, 14, 15], axis=1)
print("Array after inserting a new column:", new_array)
