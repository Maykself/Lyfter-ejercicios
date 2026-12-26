class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Hace un sonido."

class Dog(Animal):
    def speak(self):
        return "Guau"

class Cat(Animal):
    def speak(self):
        return "Miau"

dog1 = Dog("Chester")
cat1 = Cat("Luna")
    
print(f"{dog1.name} says: {dog1.speak()}") 
print(f"{cat1.name} says: {cat1.speak()}")