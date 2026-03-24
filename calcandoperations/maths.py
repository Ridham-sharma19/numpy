#performing math operations on the array
import numpy as np
array1 = np.array([1,2,3]);
array2 = np.array([4,5,6]);

array1 = array1 + 10;  #adding a scalar to the array
print("Array after adding 10:", array1);
array_sum = array1 + array2;  #adding two arrays element-wise
print("Sum of array1 and array2:", array_sum);
array_product = array1 * array2;  #multiplying two arrays element-wise
print("Product of array1 and array2:", array_product);
array_mean = np.mean(array1);  #calculating the mean of the array
print("Mean of array1:", array_mean);


