# class height_check:

#     def __init__(self,height):
#         self.height = height 

#     def __gt__(self,other):
#         if self.height > other.height :
#             print('Yes the heoight is greater')
#             # return 
#         else:
#             print('No the height is still small')


# obj1 = height_check(10)

# obj2 = height_check(20) 


# print(obj1 < obj2)

is_teaching = input()

if bool(is_teaching):
    print('Yes we are teaching')
    sub = input()
    if sub == 'python':
        print('Python is being taught')
else:
    print('No we are teaching')
