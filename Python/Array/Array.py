#Array

#It is a collection of Data , In python we do not have specific concept of
# Array but we can achieve using List datatype .

#Another way we can achieve it is using NumPy Arrays ,which is a part of
# NumPy Module .

#Approach - 1 : Built in module

import array
numbers=array.array('i',[1,2,3,4,5,6,7,8,9])
print(numbers)
numbers.append(10)
print(numbers)

#Indexing
print(numbers[0])

#typecode represents the type of data , i for integers , f for float and
# d for double

#Approach - 2 :

import numpy as np
a=np.array([1,2,3,4,5])
print(a,type(a))
print(a*2)

#Multi-dimensional Array
b=np.array([[1,2,3,4,5],[6,7,8,9,10]])
print(b)
