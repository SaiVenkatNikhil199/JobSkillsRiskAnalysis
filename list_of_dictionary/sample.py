emps = []
class Employee:
    def __init__(self,id,name,salary):
        self.id = id
        self.name = name 
        self.salary = salary


def add_emp(emp_id,emp_name,emp_salary):
    try:
        for emp in emps:
            if(emp_id == emp.id):
                print(f"Employee with id '{emp_id}' already exists" )
                return
        emp = Employee(emp_id,emp_name,emp_salary)
        emps.append(emp)
    except Exception as e:
        print(e)
    
def display_emps():
    try:
        for each_emp in emps:
            print(f"Employee Id: {each_emp.id} , Employee Name: {each_emp.name}, Employee Salary: {each_emp.salary} ")
    except Exception as e:
        print(e)

def update_emp(old_id,new_id):
    try:
        for emp in emps:
            if (old_id != emp.id):
                # emp.id = new_id
                print(f"Employee with the Id '{old_id}'' ")
                return 
            else:
                emp.id = new_id 
                return
    except Exception as e:
        print(e)

def delet_emp(ep_id):
    try:
        for emp in emps:
            if(emp.id == ep_id):
                emps.remove(emp)
                return
    except Exception as e:
        print(e)




if __name__ == '__main__':


    while(True):
        option = int(input())
        if option == 1:
            emp_id = int(input())
            emp_name = input()
            emp_salary = float(input())
            add_emp(emp_id,emp_name,emp_salary)
        elif option == 2:
            display_emps()
        elif option == 3:
            old_id = int(input())
            new_id = int(input())
            update_emp(old_id,new_id)
        elif option == 4:
            id = int(input())
            delet_emp(id)

        else:
            break


