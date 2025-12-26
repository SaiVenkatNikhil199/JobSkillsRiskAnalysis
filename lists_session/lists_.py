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


my_tuple = (1,2,2,2,2,3,4)
my_set = set(my_tuple)
print(my_set)
my_tuple[-1][0] = 121
my_tuple_1 = (9)

for i in my_tuple:
    print(i)
len_tuple = my_tuple.index(3)
print(len_tuple)

print(len(my_tuple))

