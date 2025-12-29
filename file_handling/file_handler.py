# file handling write operation
file = open('data.txt','w')
file.write("This is using write opereration")
file.close()

# file handling append operation
file2 = open('data.txt','a')  
file2.write("This is CSS\n")
file2.close()

# file handling read operation
file3 = open('data.txt','r')
my_data = file3.read()
print(len(my_data))
file3.close()

file4 = open('data.txt','r')
lines = file4.readlines()
print(lines)
file4.close()

file5 = open('data.txt','r')
lines = file5.readline()
print(len(lines))
file5.close()


