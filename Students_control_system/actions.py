#This module contains the actions for the student control system, including adding a student and validating inputs.
import data


def add_student():
    name, group, grade_spanish, grade_english, grade_social, grade_science = validate_inputs()
    if not dedup_students(name, group, data.load_students_from_csv()):
        print("A student with the same name and group already exists. Please enter a unique student.")
        return None
    student = Students(name, group, grade_spanish, grade_english, grade_social, grade_science)
    return student

#The validations are worked  inside the validation functions, which are called from the add_student function. 
#The validate_inputs function prompts the user for input and checks if the input is valid using the validation functions. 
#If the input is invalid, it prompts the user to enter the information again until valid input is provided.
def validate_inputs():
    while True:
        name = input("Enter the student's name: ")
        if validate_student_name(name):
            break
        print("Invalid name. Please enter a valid name.")

    while True:
        group = input("Enter the student's group (e.g., 12A): ")
        if validate_student_group(group):
            break
        print("Invalid group. Please enter a valid group (e.g., 12A).")

    while True:
        try:
            grade_spanish = float(input("Enter the student's Spanish grade (0-100): "))
        except ValueError:
            print("Invalid input. Please enter a numeric value for the grade.")
            continue
        if validate_student_grade(grade_spanish):
            break
        print("Invalid grade. Please enter a valid grade between 0 and 100.")

    while True:
        try:
            grade_english = float(input("Enter the student's English grade (0-100): "))
        except ValueError:
            print("Invalid input. Please enter a numeric value for the grade.")
            continue
        if validate_student_grade(grade_english):
            break
        print("Invalid grade. Please enter a valid grade between 0 and 100.")

    while True:
        try:
            grade_social = float(input("Enter the student's Social Studies grade (0-100): "))
        except ValueError:
            print("Invalid input. Please enter a numeric value for the grade.")
            continue
        if validate_student_grade(grade_social):
            break
        print("Invalid grade. Please enter a valid grade between 0 and 100.")

    while True:
        try:
            grade_science = float(input("Enter the student's Science grade (0-100): "))
        except ValueError:
            print("Invalid input. Please enter a numeric value for the grade.")
            continue
        if validate_student_grade(grade_science):
            break
        print("Invalid grade. Please enter a valid grade between 0 and 100.")

    return name, group, grade_spanish, grade_english, grade_social, grade_science

def validate_student_name(name):
    if name.strip() and name.replace(" ", "").isalpha():
        return True
    else:
        return False
def validate_student_group(group):
    if len(group) == 3 and group[:2].isdigit() and group[2].isalpha() and group[2].isupper():
        return True
    else:
        return False
def validate_student_grade(grade):
    try:
        grade = float(grade)
        if 0 <= grade <= 100:
            return True
        else:
            return False
    except ValueError:
        return False

def top_3_students(students):
    sorted_students = sorted(students, key=lambda student: student.average_grade(), reverse=True)
    return sorted_students[:3]

def average_grade_of_students(students):
    if not students:
        return 0
    total_average = sum(student.average_grade() for student in students)
    return total_average / len(students)

def dedup_students(name, group, students):
    unique_key = f"{name}_{group}"
    for student in students:
        if f"{student.name}_{student.group}" == unique_key:
            return False
    return True

#class to represent a student with their name, group, and grades in various subjects.
class Students:
    def __init__(self, name, group, grade_spanish, grade_english, grade_social, grade_science):
        self.name = name
        self.group = group
        self.grade_spanish = grade_spanish
        self.grade_english = grade_english
        self.grade_social = grade_social
        self.grade_science = grade_science
    def __str__(self):
        return f"\nName: {self.name}\nGroup: {self.group}\nSpanish: {self.grade_spanish}\nEnglish: {self.grade_english}\nSocial Studies: {self.grade_social}\nScience: {self.grade_science}"
    def average_grade(self):
        return (self.grade_spanish + self.grade_english + self.grade_social + self.grade_science) / 4
    def is_failed(self):
        failed_status = self.grade_spanish < 60 or self.grade_english < 60 or self.grade_social < 60 or self.grade_science < 60
        return failed_status
