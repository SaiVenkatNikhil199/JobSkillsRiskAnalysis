enrollments = []


class StudentGradeInvalidError(Exception):
    pass


def add_enrollment(student_id, student_name, course_name, grade):

    for record in enrollments:
        if record["student_id"] == student_id:
            print("Student already exists")
            return

    if grade < 0 or grade > 100:
        raise StudentGradeInvalidError("Invalid Grade")

    enrollments.append({
        "student_id": student_id,
        "student_name": student_name,
        "course_name": course_name,
        "grade": grade
    })

    print(f"Student : {student_name} enrolled successfully")


def update_student_grade(student_id, new_grade):

    for record in enrollments:
        if record["student_id"] == student_id:
            old = record["grade"]
            record["grade"] = new_grade
            print(f"Grade updated from {old} to {new_grade}")
            return

    print(f"Student with ID {student_id} does not exist")


def delete_enrollment(student_id):

    for record in enrollments:
        if record["student_id"] == student_id:
            enrollments.remove(record)
            print(f"Student with ID {student_id} deleted successfully")
            return

    print(f"Student with ID {student_id} does not exist")


def view_all_enrollments():

    if not enrollments:
        print("No enrollments available")
        return

    for record in enrollments:
        print(
            f"{{StudentID : {record['student_id']}, StudentName : {record['student_name']}, Course : {record['course_name']}, Grade : {record['grade']}}}"
        )


def view_students_by_grade(min_grade):

    result = [record["student_name"] for record in enrollments if record["grade"] >= min_grade]

    if result:
        print(f"Students scoring >= {min_grade} : {result}")
    else:
        print("No students found")


def parse_enrollment_input(user_input):

    parts = user_input.split()

    option = int(parts[0])
    student_id = int(parts[1])
    grade = int(parts[-1])

    name_course = parts[2:-1]

    mid = len(name_course) // 2
    student_name = " ".join(name_course[:mid])
    course_name = " ".join(name_course[mid:])

    return option, student_id, student_name, course_name, grade


def display_menu():

    print("\nStudent Course Enrollment System")
    print("1 Add Student Enrollment")
    print("2 Update Student Grade")
    print("3 Delete Enrollment")
    print("4 View All Enrollments")
    print("5 View Students by Grade")
    print("6 Exit")


def main():

    while True:

        display_menu()

        option = int(input("Enter option: "))

        if option == 1:

            user_input = input("Enter input (1 student_id student_name course_name grade): ")

            try:
                _, student_id, student_name, course_name, grade = parse_enrollment_input(user_input)
                add_enrollment(student_id, student_name, course_name, grade)
            except StudentGradeInvalidError as e:
                print(e)

        elif option == 2:

            student_id = int(input("Enter student ID: "))
            new_grade = int(input("Enter new grade: "))
            update_student_grade(student_id, new_grade)

        elif option == 3:

            student_id = int(input("Enter student ID: "))
            delete_enrollment(student_id)

        elif option == 4:

            view_all_enrollments()

        elif option == 5:

            min_grade = int(input("Enter minimum grade: "))
            view_students_by_grade(min_grade)

        elif option == 6:

            print("Exiting program")
            break

        else:

            print("Invalid option")


if __name__ == "__main__":
    main()