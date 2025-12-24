import pandas 

data = {
    'names_list': ['John','Arjun','sai','John'],
    'grades': [65,87,65,90]
}

students = pandas.DataFrame(data)

print(students)
print(type(students))


print(students['names_list'])
print(type(students['names_list']))

print(students.shape)

print(students.columns)

print(students.describe())

print(students.info())


print(students[students['grades'] > 65])

# pandas.reac_csv('/path') 

print(students.groupby(students['names_list']).mean())

