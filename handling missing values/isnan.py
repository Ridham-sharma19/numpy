# isnan:- it is used to check for NaN (Not a Number) values in an array. It returns a boolean array of the same shape, where True indicates the presence of NaN values and False indicates the absence of NaN values.
import numpy as np
array = np.array([1, 2, np.nan, 4, 5])
nan_mask = np.isnan(array)
print("Original array:", array)
print("Boolean array indicating NaN values:", nan_mask)

if(np.nan==np.nan):
    print("NaN is equal to NaN")#we can not compare it