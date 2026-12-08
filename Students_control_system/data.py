import csv
from platform import system  
import actions

file_route = r"C:\Users\jesus\OneDrive\Escritorio\Estudios\lyfter\Lyfter-ejercicios\Students_control_system\data_students.csv"

def load_students_from_csv():
    students = []
    with open(file_route, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            student = {
                'name': row['name'],
                'group': row['group'],
                'grade_spanish': float(row['grade_spanish']),
                'grade_english': float(row['grade_english']),
                'grade_social': float(row['grade_social']),
                'grade_science': float(row['grade_science'])
            }
            student_obj = actions.Students(**student)
            students.append(student_obj)
    return students

def save_students_to_csv(students):
    with open(file_route, mode='w', newline='') as file:
        fieldnames = ['name', 'group', 'grade_spanish', 'grade_english', 'grade_social', 'grade_science']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for student in students:
            writer.writerow({
                'name': student.name,
                'group': student.group,
                'grade_spanish': student.grade_spanish,
                'grade_english': student.grade_english,
                'grade_social': student.grade_social,
                'grade_science': student.grade_science
            })