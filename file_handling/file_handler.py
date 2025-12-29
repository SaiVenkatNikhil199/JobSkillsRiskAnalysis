# file handling write operation
# try:
#     file = open('data.json','w')
#     file.write("This is using write opereration")
#     file.close()
# except FileNotFoundError as e:
#     print(e)


# file handling append operation
# file2 = open('data.txt','a')  
# file2.write("This is CSS\n")
# file2.close()

# # file handling read operation
# file3 = open('data.txt','r')
# my_data = file3.read()
# print(len(my_data))
# file3.close()

# file4 = open('data.txt','r')
# lines = file4.readlines()
# print(lines)
# file4.close()

# file5 = open('data.txt','r')
# lines = file5.readline()
# print(len(lines))
# file5.close()
import gzip
import json 
with gzip.open('data.txt.gz','r') as f:
    f.read()

with open('data.txt','r') as file6:
    data = file6.read()

print(data)

with open('my_file.json','r') as f:
    json.dumps() 





