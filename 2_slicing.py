import numpy as np

array = np.array([[1, 2, 3, 4],
                  [5, 6, 7, 8],
                  [9, 10 , 11, 12],
                  [13, 14, 15, 16]])

# Slicing in python means taking elements from one given index to another given index
# We can define the step, like this: [start:end:step]
# array[start:end:step]

print(array[0:4:2])
# reverse the matrix
print(array[::-1])

# Accessing columns
# print any one column
print(array[:,0]) # : means selecting all parts of the row, 0 means selecting all 0 index column items

# print first 3 columns
print(array[:,:3])

# Let's mix row and column selection
# first and second last row, first and second last column
print(array[::2,::2])