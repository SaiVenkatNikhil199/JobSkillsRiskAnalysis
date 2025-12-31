import pytest
import main


# 1. Create student and add marks
def test_student_add_marks():
    s = main.Student("Nikhil")
    s.add_mark(80)
    s.add_mark(90)

    assert s.marks == [80, 90]


# 2. Calculate average normally
def test_calculate_average_normal():
    s = main.Student("Sai")
    s.marks = [50, 60, 70]

    assert s.calculate_average() == 60


# 3. Average when no marks
def test_calculate_average_empty():
    s = main.Student("Empty")
    assert s.calculate_average() == 0


# 4. Program output — valid input
import pytest
import runpy
import main


def test_program_valid_input(monkeypatch, capsys):
    inputs = iter(["3", "Ravi", "80", "90", "100"])
    monkeypatch.setattr("builtins.input", lambda: next(inputs))

    runpy.run_module("main", run_name="__main__")

    output = capsys.readouterr().out.strip().split("\n")

    assert output[0] == "Student Name: Ravi"
    assert output[1] == "Marks: [80, 90, 100]"
    assert output[2] == "Average Marks: 90.00"



# 5. Program with zero subjects
def test_program_zero_subjects(monkeypatch, capsys):
    inputs = iter(["0", "John"])
    monkeypatch.setattr("builtins.input", lambda: next(inputs))

    runpy.run_module("main", run_name="__main__")

    output = capsys.readouterr().out.strip().split("\n")

    assert output[0] == "Student Name: John"
    assert output[1] == "Marks: []"
    assert output[2] == "Average Marks: 0.00"



# 6. Program invalid marks input
def test_invalid_mark(monkeypatch, capsys):
    inputs = iter(["2", "Maya", "abc", "50"])
    monkeypatch.setattr("builtins.input", lambda: next(inputs))

    runpy.run_module("main", run_name="__main__")

    output = capsys.readouterr().out.strip()
    assert output == "Invalid input! Please enter numeric values for marks and subject count."



# 7. Program invalid subject count
def test_invalid_subject_count(monkeypatch, capsys):
    inputs = iter(["abc"])
    monkeypatch.setattr("builtins.input", lambda: next(inputs))

    runpy.run_module("main", run_name="__main__")

    output = capsys.readouterr().out.strip()
    assert output == "Invalid input! Please enter numeric values for marks and subject count."



# 8. Large marks values
def test_large_marks_average():
    s = main.Student("Big")
    s.marks = [1000, 2000, 3000]

    assert s.calculate_average() == 2000


# 9. Negative marks (allowed)
def test_negative_marks():
    s = main.Student("Test")
    s.marks = [-10, 20]

    assert s.calculate_average() == 5


# 10. Adding multiple marks ensures order preserved
def test_marks_order():
    s = main.Student("Order")
    s.add_mark(10)
    s.add_mark(30)
    s.add_mark(20)

    assert s.marks == [10, 30, 20]
