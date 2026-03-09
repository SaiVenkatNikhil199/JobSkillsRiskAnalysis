import pytest
import main
import runpy


# 1. Add enrollment successfully
def test_add_enrollment():
    main.enrollments.clear()

    main.add_enrollment(101, "John Sam", "Python Programming", 85)

    assert main.enrollments == [
        {
            "student_id": 101,
            "student_name": "John Sam",
            "course_name": "Python Programming",
            "grade": 85
        }
    ]


# 2. Prevent duplicate student
def test_duplicate_student(capsys):
    main.enrollments.clear()

    main.add_enrollment(101, "John Sam", "Python Programming", 85)
    main.add_enrollment(101, "John Sam", "Python Programming", 85)

    output = capsys.readouterr().out.strip()

    assert "Student already exists" in output


# 3. Invalid grade exception
def test_invalid_grade():
    main.enrollments.clear()

    with pytest.raises(main.StudentGradeInvalidError):
        main.add_enrollment(101, "John Sam", "Python Programming", 150)


# 4. Update student grade
def test_update_student_grade():
    main.enrollments.clear()

    main.add_enrollment(101, "John Sam", "Python Programming", 85)
    main.update_student_grade(101, 90)

    assert main.enrollments[0]["grade"] == 90


# 5. Delete enrollment
def test_delete_enrollment():
    main.enrollments.clear()

    main.add_enrollment(101, "John Sam", "Python Programming", 85)
    main.delete_enrollment(101)

    assert main.enrollments == []


# 6. View all enrollments
def test_view_all_enrollments(capsys):
    main.enrollments.clear()

    main.add_enrollment(101, "John Sam", "Python Programming", 85)

    main.view_all_enrollments()

    output = capsys.readouterr().out.strip()

    assert "{StudentID : 101, StudentName : John Sam, Course : Python Programming, Grade : 85}" in output


# 7. View students by grade
def test_view_students_by_grade(capsys):
    main.enrollments.clear()

    main.add_enrollment(101, "John Sam", "Python Programming", 85)
    main.add_enrollment(102, "Alice Brown", "Data Science", 95)

    main.view_students_by_grade(90)

    output = capsys.readouterr().out.strip()

    assert "['Alice Brown']" in output


# 8. Parse enrollment input
def test_parse_enrollment_input():

    option, student_id, student_name, course_name, grade = main.parse_enrollment_input(
        "1 101 John Sam Python Programming 85"
    )

    assert option == 1
    assert student_id == 101
    assert student_name == "John Sam"
    assert course_name == "Python Programming"
    assert grade == 85


# 9. Program execution test
def test_program_add_student(monkeypatch, capsys):

    inputs = iter([
        "1",
        "1 101 John Sam Python Programming 85",
        "6"
    ])

    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    runpy.run_module("main", run_name="__main__")

    output = capsys.readouterr().out

    assert "Student : John Sam enrolled successfully" in output


# 10. Empty enrollment list
def test_empty_enrollment_list(capsys):

    main.enrollments.clear()

    main.view_all_enrollments()

    output = capsys.readouterr().out.strip()

    assert output == "No enrollments available"