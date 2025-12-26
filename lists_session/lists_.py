# first way , the size of the list

# n = int(input())
# my_list = []
# for i in range(n):
#     val = int(input())
#     my_list.append(val)

# # 3 --> size 
# # 90
# # 89
# # 91

# # [90,89,91]

# '90 89 91'

# marks = input().split() # --> ['90','89','91'] --> marks
# my_list2 = []

# for i in range(len(marks)):
#     my_list2.append(float(marks[i]))

# list(map(float,input().split()))


# [float(i) for i in input().split()]

# 2
# 'sai Arjun John' 
# '90 89 91'

# names = []
# marks = []
# for i in range(n):
#     for i in input().split():
#         names.append(i)
    
#     for i in input().split():
#         marks.append(float(i))


# tuples 


# my_tuple = (1,2,2,2,2,3,4,[1,2,3])
# my_set = set(my_tuple)
# print(my_set)
# my_tuple[-1][0] = 121
# my_tuple_1 = (9,)
# print(type(my_tuple_1))
# for i in my_tuple:
#     print(i)
# len_tuple = my_tuple.index(3)
# print(len_tuple)

# print(len(my_tuple))

# del my_tuple

# print(my_tuple)

# tuple1 = (1,2,3,4,5)

# a,b,c = tuple1 


# a,b,*c =  tuple1


# print(a)
# print(b)
# print(c)
# list1 = [1,2,3,4,5]

# a,b,c,d,e = list1 

# print(a)
# print(b)
# print(c)
# print(d)
# print(e)



# tuple2 = (4,5,6)
# print(tuple1)
# print(tuple2)
# print(tuple1 + tuple2)
# print(tuple1[0:])
# list1 = [55,55,56,90,55]

# my_indexes = []
# for i in range(len(list1)):
#     if list1[i] == 55:
#         my_indexes.append(i)

# print(list1)
# list1.pop(
#     my_indexes[-1]
# )
# print(list1)
# # list1.remove(list1[count-1])

# # count = list1.count(55)
# # list1.remove(list1[count-1])

# # print(list1.index(55))
# # print(list1.index(55))

# # list1.

# def add(a,b):
#     return a,b,a+b  

# add_result = add(1,2)
# print(type(add_result))

# num1,num2,result_val = add_result
# print(num1)
# print(num2)
# print(result_val)

my_list = [2,5]

my_copied_list = my_list
my_copied_list[-1] = 500

print(my_list)
print(my_copied_list)
