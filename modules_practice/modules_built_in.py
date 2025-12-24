# numpy -- numerical python

# import numpy 

import numpy

my_numpy_array = numpy.array([1,2,3,4,2.3]) 
my_python_list = [1,2,3.4,'abc']
print(my_python_list)
print(my_numpy_array)
print(type(my_numpy_array))

print(my_numpy_array.shape)

print(my_numpy_array[0:2])

my_numpy_array[0] = 121 

print(my_numpy_array)

data_arr = [1,2,3,4,5]
result = data_arr * 2 


print(result)


data_arr_numpy = numpy.array([1,2,3,4,5])

result_numpy = data_arr_numpy % 2 
print(result_numpy)

print([1,2,3] + [1,2,3])