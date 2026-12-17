from abc import ABC, abstractmethod


class Shape(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def Calculate_area(self):
        pass

    @abstractmethod
    def Calculate_perimeter(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def Calculate_area(self):
        return self.width * self.height

    def Calculate_perimeter(self):
        return 2 * (self.width + self.height)

class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def Calculate_area(self):
        return 3.14159 * self.radius ** 2

    def Calculate_perimeter(self):
        return 2 * 3.14159 * self.radius    

class Square(Shape):
    def __init__(self, side_length):
        super().__init__("Square")
        self.side_length = side_length

    def Calculate_area(self):
        return self.side_length ** 2

    def Calculate_perimeter(self):
        return 4 * self.side_length

# Example usage:
rect = Rectangle(5, 10)
print(f"{rect.name} Area: {rect.Calculate_area()}, Perimeter: {rect.Calculate_perimeter()}")
circ = Circle(7)
print(f"{circ.name} Area: {circ.Calculate_area()}, Perimeter: {circ.Calculate_perimeter()}")
sq = Square(4)
print(f"{sq.name} Area: {sq.Calculate_area()}, Perimeter: {sq.Calculate_perimeter()}")
