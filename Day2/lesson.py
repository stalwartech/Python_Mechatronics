# learning numpy array, shapes, indexing, vectorization and basic statistics with numpy

import numpy as np

readings = np.array([1, 2, 3, 4, 5]) # create a numpy array from a list

print(readings.std()) # print the standard deviation of the numpy array
print(readings.shape) # print the shape of the numpy array
print(readings[2]) # print the third element of the numpy array
print(readings ** 2 + readings*3) # Vectorization is the ability to perform operations on entire arrays rather than individual elements. This allows for faster computations and more concise code.
print(readings.mean()) # print the mean of the numpy array
print(readings.reshape(5,1)) # reshape the numpy array to a 5x1 array that is row x columns

