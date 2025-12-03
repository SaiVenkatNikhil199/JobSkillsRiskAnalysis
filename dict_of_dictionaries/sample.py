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

def update_emp(old_id,new_name):
    try:
        for key,value in emps.items():
            if(old_id == key):
                value['name'] = new_name 
                return 
    except Exception as e:
        print(e)
    
def update_emp(old_id,new_id,new_name,new_salary):
    try:
        if old_id not in emps:
            print('Employye wuth the id does not exist')
            return 
        if old_id == new_id and new_id in emps:
            print('Cannot update')
            return


        existing_data = emps.pop(old_id)

        existing_data['name'] = new_name 
        existing_data['salary'] = new_salary 

        emps[new_id] = existing_data
    except Exception as e:
        print(e)



def delete_emp(old_id):
    try:
        removed = emps.pop(old_id, None)
        if removed is not None:
            print(f"Employee deleted successfully")
        else:
            print(f"Employee with the Id : '{old_id}' does not exist")
    except Exception as e:
        print(e)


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


