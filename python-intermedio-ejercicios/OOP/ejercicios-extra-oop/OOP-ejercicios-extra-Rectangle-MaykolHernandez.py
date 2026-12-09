#Rectangle class with area and perimeter methods, including error handling for negative dimensions

class Rectangle_object:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        try:
            if self.width < 0 or self.height < 0:
                raise ValueError("Width and height must be non-negative.")
        except ValueError as e:
            print(e)
            return None
        return self.width * self.height

    def get_perimeter(self):
        try:
            if self.width < 0 or self.height < 0:
                raise ValueError("Width and height must be non-negative.")
        except ValueError as e:
            print(e)
            return None
        return 2 * (self.width + self.height)


# testing the Rectangle_object class
rectangle1 = Rectangle_object(5, 10)
print("Area:", rectangle1.get_area())
print("Perimeter:", rectangle1.get_perimeter())
rectangle2 = Rectangle_object(-5, 10)
print("Area:", rectangle2.get_area())
print("Perimeter:", rectangle2.get_perimeter())




