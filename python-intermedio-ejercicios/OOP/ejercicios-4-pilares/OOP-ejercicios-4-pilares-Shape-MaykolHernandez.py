class shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        pass

    def perimeter(self):
        pass

class rectangle(shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class circle(shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14159 * self.radius    

class square(shape):
    def __init__(self, side_length):
        super().__init__("Square")
        self.side_length = side_length

    def area(self):
        return self.side_length ** 2

    def perimeter(self):
        return 4 * self.side_length

# Example usage:
rect = rectangle(5, 10)
print(f"{rect.name} Area: {rect.area()}, Perimeter: {rect.perimeter()}")
circ = circle(7)
print(f"{circ.name} Area: {circ.area()}, Perimeter: {circ.perimeter()}")
sq = square(4)
print(f"{sq.name} Area: {sq.area()}, Perimeter: {sq.perimeter()}")
