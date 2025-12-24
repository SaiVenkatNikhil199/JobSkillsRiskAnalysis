# numpy -- numerical python

# import numpy 

import numpy
import random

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

print(data_arr_numpy + data_arr_numpy + data_arr_numpy)

student_grades = [90,45,67,89]
student_grades_numpy = numpy.array([90,45,67,89])

for i in student_grades:
    if i > 70:
        print(i)


print(student_grades_numpy[student_grades_numpy > 70].shape)
# numpy.arange(2,100)
random.seed(0)
random_num1 = random.randint(1,100)
random_num2 = random.randint(100,200)
print(numpy.arange(random_num1,random_num2))

np_zero = numpy.zeros((2,3))
np_identity = numpy.identity(5)

print(np_zero)
print(np_identity)
# print(student_grades_numpy.)

np_row = numpy.array([1,2,3,4,5])
np_col = numpy.array([
    [1],
    [2],
    [3],
    [4],
    [5]
])
print(np_row.shape)
print(np_col.shape)

final_numpu_mat = np_row + np_col 

print(final_numpu_mat)

print(final_numpu_mat.shape)

new_row_array = numpy.append(np_row,123)
new_row_array.sum()
new_row_array.mean()
print(new_row_array.shape)
new_row_array.resize((1,6))
print(new_row_array.shape)
print(new_row_array[0])

print(final_numpu_mat[0][0])

print(final_numpu_mat[1,:])
dummy_arr = numpy.array([])

# a = int(input())
# b = int(input())
# for i in range(a):
#     for j in range(b):
#         dummy_arr[i,j] = int(input())

# numpy.arange(a,b)

final_resized_mat = numpy.arange(15,21).reshape(2,3)
# 15 16 17 18 19 20

print(final_resized_mat)


