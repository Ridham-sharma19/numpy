#fancy indexing - allows you to select specific elements from an array using an array of indices or a boolean array
import numpy as np
array = np.array([10, 20, 30, 40, 50])
#selecting specific elements using an array of indices
print("Fancy indexing with array of indices:", array[[0, 2, 4]])

#now applying condition

print("Fancy indexing with boolean array:", array[array > 25]);