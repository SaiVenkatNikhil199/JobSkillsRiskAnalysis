# test_main.py
import pytest
import main

def setup_function():
    """Reset the students list before each test"""
    main.students.clear()

# 1. Add Student successfully
def test_add_student_success():
    msg = main.add_student(101, "Alice Johnson", "10th", 450)
    assert msg == "Added student: Alice Johnson 10th 450 (ID: 101)"

# 2. Add Student duplicate ID
def test_add_student_duplicate():
    main.add_student(101, "Alice Johnson", "10th", 450)
    msg = main.add_student(101, "Bob Smith", "12th", 480)
    assert msg == "Error: Student with ID '101' already exists."

# 3. Show students when empty
def test_show_students_empty():
    result = main.show_students()
    assert result == "No students in system"

# 4. Show students when non-empty
def test_show_students_nonempty():
    main.add_student(101, "Alice Johnson", "10th", 450)
    main.add_student(102, "Bob Smith", "12th", 480)
    result = main.show_students()
    assert "101 Alice Johnson 10th 450" in result
    assert "102 Bob Smith 12th 480" in result

# 5. Update grade successfully
def test_update_grade_success():
    main.add_student(102, "Bob Smith", "12th", 480)
    msg = main.update_grade(102, "11th")
    assert msg == "Updated grade for student ID 102 to 11th"

# 6. Update grade with non-existent ID
def test_update_grade_not_found():
    msg = main.update_grade(999, "11th")
    assert msg == "Error: Student with ID '999' not found."

# 7. Update marks successfully
def test_update_marks_success():
    main.add_student(101, "Alice Johnson", "10th", 450)
    msg = main.update_marks(101, 470)
    assert msg == "Updated marks for student ID 101 to 470"

# 8. Update marks with non-existent ID
def test_update_marks_not_found():
    msg = main.update_marks(999, 500)
    assert msg == "Error: Student with ID '999' not found."

# 9. Delete student successfully
def test_delete_student_success():
    main.add_student(101, "Alice Johnson", "10th", 450)
    msg = main.delete_student(101)
    assert msg == "Deleted student with ID: 101"

# 10. Delete student not found
def test_delete_student_not_found():
    msg = main.delete_student(101)
    assert msg == "Error: Student with ID '101' not found."

# 11. Search student found
def test_search_student_found():
    main.add_student(101, "Alice Johnson", "10th", 450)
    msg = main.search_student("Alice Johnson")
    assert msg == "101 Alice Johnson 10th 450"

# 12. Search student not found
def test_search_student_not_found():
    msg = main.search_student("Bob Smith")
    assert msg == "No student found with name Bob Smith"
