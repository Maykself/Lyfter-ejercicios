import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
    
    def GetArea(self):
        print("El area del Circulo es:" + str(math.pi * self.radius**2))

circulo1 = Circle(5)

circulo1.GetArea()
