# import numpy and give it a nickname (Must be imported in every NumPy file)
import numpy as np
# Just checking the version
print(np.__version__)


# List -> NumPy Array
numbers = np.array([1, 2, 3, 4, 5])
print(numbers)
# NumPy can do arithmetic operations in each of the array elements
print(numbers + 5)
print(numbers - 5)
print(numbers * 5)
print(numbers / 5)


# Multidimensional array
oneDArray = np.array(['A', 'B', 'C'])
print(oneDArray.ndim) # ndim - number of dimesion

twoDArray = np.array([['Md.', 2, 3],
                      [1, 2, 'Adib'],
                      [1, 'Chowdhury', 3]
                      ])
print(twoDArray.ndim)

threeDArray = np.array([[[1, 2, 3], [1, 2, 3], [1, 2, 3]], 
                            [[1, 2, 3], [1, 'multidimensional indexing will print me!', 3], [1, 2, 3]],
                                [[1, 2, 3], [1, 2, 3], [1, 2, 3]]
                                ])
print(threeDArray.ndim)
print(threeDArray.shape) # shape of the array

print(threeDArray[1,1,1]) # Multidimensional Indexing (Only for NumPy. In Python, Chain indexing is used)

# Print my name from twoDArray
firstName = twoDArray[0,0] + ' ' + twoDArray[1,2]
lastName = twoDArray[2,1]
fullName = firstName + ' ' + lastName
print(fullName)