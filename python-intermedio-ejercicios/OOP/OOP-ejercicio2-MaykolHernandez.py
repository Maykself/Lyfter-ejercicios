import math

class Bus:
    def __init__(self, max_passengers):
        self.max_passengers = max_passengers
        self.current_passengers = 0
    
    def InsertPassenger(self):
        if self.current_passengers < self.max_passengers:
            self.current_passengers += 1
            print(f"Pasajero agregado. Pasajeros actuales: {self.current_passengers}")
        else:
            print("El autobús está lleno. No se pueden agregar más pasajeros.")
    def RemovePassenger(self):
        if self.current_passengers > 0:
            self.current_passengers -= 1
            print(f"Pasajero removido. Pasajeros actuales: {self.current_passengers}")
        else:
            print("El autobús está vacío. No hay pasajeros para remover.")
        
class Person:
    def __init__(self, name):
        self.name = name
        
while True:
    max_passengers = int(input("Ingrese la cantidad máxima de pasajeros del autobús: "))
    bus = Bus(max_passengers)
    
    while True:
        action = input("Ingrese 'a' para agregar un pasajero, 'r' para remover un pasajero o 'q' para salir: ")
        
        if action == 'a':
            bus.InsertPassenger()
        elif action == 'r':
            bus.RemovePassenger()
        elif action == 'q':
            print("Saliendo del programa.")
            break
        else:
            print("Acción no válida. Intente nuevamente.")
    
    break
        