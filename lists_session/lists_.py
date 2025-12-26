# first way , the size of the list

n = int(input())
my_list = []
for i in range(n):
    val = int(input())
    my_list.append(val)

# 3 --> size 
# 90
# 89
# 91

# [90,89,91]

'90 89 91'

marks = input().split() # --> ['90','89','91'] --> marks
my_list2 = []

for i in range(len(marks)):
    my_list2.append(float(marks[i]))

list(map(float,input().split()))


[float(i) for i in input().split()]

2
'sai Arjun John' 
'90 89 91'

names = []
marks = []
for i in range(n):
    for i in input().split():
        names.append(i)
    
    for i in input().split():
        marks.append(float(i))




