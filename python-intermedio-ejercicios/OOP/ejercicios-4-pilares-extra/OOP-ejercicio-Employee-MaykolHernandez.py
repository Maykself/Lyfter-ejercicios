

class Employee:
    def __init__(self, __name, __salary):
        self.__name = __name
        self.salary = __salary

    @property
    def salary(self):
        return self.__salary
    
    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Salary cannot be negative")
        self.__salary = value

    def promote(self, percentage_increase):
        increase = self.__salary * percentage_increase 
        self.salary += increase
        print(f"{self.__name} has been promoted. New salary: {self.__salary}")

    @property
    def name(self):
        return self.__name

# Example usage:
try:
    employee = Employee("John Doe", -1000)
    print(f"Employee Name: {employee.name}, Salary: {employee.salary}")       
    employee.promote(0.1)  # Promote by 10%
    print(f"Employee Name: {employee.name}, Salary: {employee.salary}") 
except ValueError as e:
    print(e)
