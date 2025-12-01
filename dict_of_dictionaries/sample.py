emps = {}

def add_emp(id,name,salary):
    try:
        for emp_id in emps.keys():
            if emp_id == id:
                print('Employee already exists')
                return 
        
        emps[id] = {
            'name' : name,
            'salary' : salary
        }
        print('Employee added successfully')
    except Exception as e:
        print(e)

def display():
    try:
        for key,value in emps.items():
            print(f"Employee Id: {key}, Employee name: {value['name']}, Employee Salary: {value['salary']}")
    except Exception  as e:
        print(e)

def update_emp(old_id,new_id):
    try:
        

if __name__ == '__main__':

    while True:
        option = int(input())

        if option == 1:
            emp_id = int(input())
            name = input()
            salary = float(input())
            add_emp(emp_id,name,salary)

        elif option == 2:
            display()


