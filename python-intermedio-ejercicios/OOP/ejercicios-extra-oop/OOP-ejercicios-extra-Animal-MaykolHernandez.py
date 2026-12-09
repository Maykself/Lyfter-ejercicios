class animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        print("Makes a sound.")

class dog(animal):
    def make_sound(self):
        return "Guau"

class cat(animal):
    def make_sound(self):
        return "Miau"

dog1 = dog("Chester")
cat1 = cat("Luna")
    
print(f"{dog1.name} says: {dog1.make_sound()}") 
print(f"{cat1.name} says: {cat1.make_sound()}")