import pandas 

data = {
    'names_list': ['John','Arjun','sai'],
    'grades': ['A','B','B+']
}

students = pandas.DataFrame(data)

print(students)
print(type(students))


print(students['names_list'])
print(type(students['names_list']))

students.