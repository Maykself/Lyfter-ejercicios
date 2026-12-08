def create_student(students_list):
	name = input("Inserte su nombre: ")
	score = input("Inserte su nota: ")

	students_list.append({
		"name": name,
		"score_1": score_1,
		# (...)
	})
 
class Student:
    def __init__(self, name, score_1):
        self.name = name
        self.score_1 = score_1
	