
from abc import ABC, abstractmethod

#Clase de vehiculo
class Vehicle(ABC):
    def __init__(self, brand, year):
        self.__brand = brand
        self.__year = year

    #getters 
    @property
    def brand(self):
        return self.__brand

    @property
    def year(self):
        return self.__year

    @abstractmethod
    def get_info(self):
        return f"Brand: {self.__brand}, Year: {self.__year}"


#Clase hija Car
class Car(Vehicle):
    def __init__(self, brand, year, doors):
        super().__init__(brand, year)
        self.__doors = doors

    @property
    def doors(self):
        return self.__doors

    
    def get_info(self):
        return f"{super().get_info()}, Doors: {self.__doors}"

#Clase hija Motorcycle
class Motorcycle(Vehicle):
    def __init__(self, brand, year, type_motorcycle):
        super().__init__(brand, year)
        self.__type_motorcycle = type_motorcycle

    @property
    def type_motorcycle(self):
        return self.__type_motorcycle

    def get_info(self):
        return f"{super().get_info()}, Type: {self.__type_motorcycle}"


#Ejemplos de uso: 

car = Car("Toyota", 2020, 4)
motorcycle = Motorcycle("Honda", 2021, "Deportiva")

print(car.get_info())
print(motorcycle.get_info())
    