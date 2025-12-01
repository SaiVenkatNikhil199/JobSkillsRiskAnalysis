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

if __name__ == '__main__':
    emp_id = int(input())
    emp_name = input()
    emp_salary = float(input())

    add_emp(emp_id,emp_name,emp_salary)
    display_emps()


