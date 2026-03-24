#slicing and indexing in numpy arrays
#slicing - extracting a portion of the array based on specified indices i,.e. start, stop, and step
#syntax: array[start:stop:step]

import numpy as np

array_1d = np.array([1, 2, 3, 4, 5])

#print(array_1d[1]) ;

#slicing the array from index 1 to 4 (excluding index 4) and step of 1

sliced_array = array_1d[1:4:2]    
print("Sliced array:", sliced_array)