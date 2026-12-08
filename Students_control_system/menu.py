import actions
import data


def menu():
    option = ''
    while option != '3':
        print("\nWelcome to the Students Control System")
        print("1. Add Students")
        print("2. View Students")
        print("3. Exit")
        print("4. Delete Student")
        print("5. Top 3 Students")
        print("6. Average Grade of Students")
        print("7. Failed Students")
        option = input("Select an option: ")
        if option == '1':
            student = actions.add_student()
            if student is None:
                print("Student not added due to invalid input.")
                continue
            students = data.load_students_from_csv()
            students.append(student)
            data.save_students_to_csv(students)
            print("Student added successfully.")
        if option == '2':
            students = data.load_students_from_csv()
            if students:
                for student in students:
                    print("Students information:\n")
                    print(student)
            else:
                print("No students to view.")
        if option == '3':
            print("Exiting the program.")
        if option == '4':
            students = data.load_students_from_csv()
            if students:
                name_to_delete = input("Enter the name of the student to delete: ")
                group_to_delete = input("Enter the group of the student to delete: ")
                unique_key = f"{name_to_delete}_{group_to_delete}"
                remaining_students = [
                    student for student in students
                    if f"{student.name}_{student.group}" != unique_key
                ]
                if len(remaining_students) < len(students):
                    data.save_students_to_csv(remaining_students)
                    print("Student deleted successfully.")
                else:
                    print("No matching student found.")
            else:
                print("No students to delete.")
        if option == '5':
            students = data.load_students_from_csv()
            if students:
                top_students = actions.top_3_students(students)
                for student in top_students:
                    print(student)
            else:
                print("No students to rank.")
        if option == '6':
            students = data.load_students_from_csv()
            if students:
                avg_grade = actions.average_grade_of_students(students)
                print(f"Average grade of all students: {avg_grade}")
            else:
                print("No students to calculate an average for.")
        if option == '7':
            students = data.load_students_from_csv()
            if not students:
                print("No students to check.")
            else:
                failed_students = [student for student in students if student.is_failed()]
                if failed_students:
                    print("Failed Students:")
                    for student in failed_students:
                        print(student)
                else:
                    print("No students have failed.")