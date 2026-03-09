import pytest
import main
import runpy


# 1. Add employee successfully
def test_add_employee():
    main.employees.clear()

    main.add_employee(101, "John Sam", 1200)

    assert main.employees == [{"id": 101, "name": "John Sam", "salary": 1200}]


# 2. Prevent duplicate employee
def test_duplicate_employee(capsys):
    main.employees.clear()

    main.add_employee(101, "John Sam", 1200)
    main.add_employee(101, "John Sam", 1200)

    output = capsys.readouterr().out.strip()
    assert "Employee already exists" in output


# 3. Invalid salary exception
def test_invalid_salary():
    main.employees.clear()

    with pytest.raises(main.EmployeeSalaryInvalidError):
        main.add_employee(101, "John Sam", -500)


# 4. Update employee salary
def test_update_employee():
    main.employees.clear()

    main.add_employee(101, "John Sam", 1200)
    main.update_employee(101, 2000)

    assert main.employees[0]["salary"] == 2000


# 5. Delete employee
def test_delete_employee():
    main.employees.clear()

    main.add_employee(101, "John Sam", 1200)
    main.delete_employee(101)

    assert main.employees == []


# 6. View all employees
def test_view_all_employees(capsys):
    main.employees.clear()

    main.add_employee(101, "John Sam", 1200)
    main.view_all_employees()

    output = capsys.readouterr().out.strip()

    assert "{EmpID : 101, EmpName : John Sam, EmpSalary : 1200}" in output


# 7. View employees by salary
def test_view_high_salary(capsys):
    main.employees.clear()

    main.add_employee(101, "John Sam", 1200)
    main.add_employee(102, "Alice Brown", 3000)

    main.view_high_salary(2000)

    output = capsys.readouterr().out.strip()

    assert "['Alice Brown']" in output


# 8. Test parse employee input
def test_parse_employee_input():

    option, emp_id, name, salary = main.parse_employee_input("1 101 John Sam 1200")

    assert option == 1
    assert emp_id == 101
    assert name == "John Sam"
    assert salary == 1200


# 9. Test program execution (add employee)
def test_program_add_employee(monkeypatch, capsys):

    inputs = iter([
        "1",
        "1 101 John Sam 1200",
        "6"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    runpy.run_module("main", run_name="__main__")

    output = capsys.readouterr().out

    assert "Employee : John Sam added successfully" in output


# 10. Test empty employee list
def test_empty_employee_list(capsys):

    main.employees.clear()

    main.view_all_employees()

    output = capsys.readouterr().out.strip()

    assert output == "No employees available"