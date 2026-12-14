#Rectangle class with area and perimeter methods, including error handling for negative dimensions

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        if self.width < 0 or self.height < 0:
            raise ValueError("Width and height must be non-negative.")
        return self.width * self.height

    def get_perimeter(self):
        if self.width < 0 or self.height < 0:
            raise ValueError("Width and height must be non-negative.") 
        return 2 * (self.width + self.height)


# testing the Rectangle class
rectangle1 = Rectangle(5, 10)
try:
    print("Area:", rectangle1.get_area())
    print("Perimeter:", rectangle1.get_perimeter())
except ValueError as e:
    print(e)

rectangle2 = Rectangle(-5, 10)

try: 
    print("Area:", rectangle2.get_area())
    print("Perimeter:", rectangle2.get_perimeter())
except ValueError as e:
    print(e)





