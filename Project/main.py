employees = []

class EmployeeSalaryInvalidError(Exception):
    pass


def add_employee(emp_id, emp_name, emp_salary):

    for emp in employees:
        if emp["id"] == emp_id:
            print("Employee already exists")
            return

    if emp_salary <= 0:
        raise EmployeeSalaryInvalidError("Invalid Salary")

    employees.append({
        "id": emp_id,
        "name": emp_name,
        "salary": emp_salary
    })

    print(f"Employee : {emp_name} added successfully")


def update_employee(emp_id, new_salary):

    for emp in employees:
        if emp["id"] == emp_id:
            old = emp["salary"]
            emp["salary"] = new_salary
            print(f"Salary updated from {old} to {new_salary}")
            return

    print(f"Employee with ID {emp_id} does not exist")


def delete_employee(emp_id):

    for emp in employees:
        if emp["id"] == emp_id:
            employees.remove(emp)
            print(f"Employee with ID {emp_id} deleted successfully")
            return

    print(f"Employee with ID {emp_id} does not exist")


def view_all_employees():

    if not employees:
        print("No employees available")
        return

    for emp in employees:
        print(f"{{EmpID : {emp['id']}, EmpName : {emp['name']}, EmpSalary : {emp['salary']}}}")


def view_high_salary(min_salary):

    result = [emp["name"] for emp in employees if emp["salary"] >= min_salary]

    if result:
        print(f"Employees earning >= {min_salary} : {result}")
    else:
        print("No employees found")


def parse_employee_input(user_input):

    parts = user_input.split()

    option = int(parts[0])
    emp_id = int(parts[1])
    emp_salary = int(parts[-1])

    emp_name = " ".join(parts[2:-1])

    return option, emp_id, emp_name, emp_salary


def display_menu():
    print("\nEmployee Management System")
    print("1 Add Employee")
    print("2 Update Employee Salary")
    print("3 Delete Employee")
    print("4 View All Employees")
    print("5 View Employees by Salary")
    print("6 Exit")


def main():

    while True:

        display_menu()

        option = int(input("Enter option: "))

        if option == 1:

            user_input = input("Enter input (1 emp_id emp_name emp_salary): ")

            try:
                _, emp_id, emp_name, emp_salary = parse_employee_input(user_input)
                add_employee(emp_id, emp_name, emp_salary)
            except EmployeeSalaryInvalidError as e:
                print(e)

        elif option == 2:

            emp_id = int(input("Enter employee ID: "))
            new_salary = int(input("Enter new salary: "))
            update_employee(emp_id, new_salary)

        elif option == 3:

            emp_id = int(input("Enter employee ID: "))
            delete_employee(emp_id)

        elif option == 4:

            view_all_employees()

        elif option == 5:

            min_salary = int(input("Enter minimum salary: "))
            view_high_salary(min_salary)

        elif option == 6:

            print("Exiting program")
            break

        else:

            print("Invalid option")


if __name__ == "__main__":
    main()