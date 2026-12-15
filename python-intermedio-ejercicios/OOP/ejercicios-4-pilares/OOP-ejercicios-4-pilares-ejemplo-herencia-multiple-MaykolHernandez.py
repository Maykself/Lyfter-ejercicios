# Ejemplo de herencia múltiple en Python capturado en: https://pythones.net/herencia-multiple-en-python-oop/

class Estudiante:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

class Universidad:
    def __init__(self, nombre_universidad):
        self.nombre_universidad = nombre_universidad  

class Programacion(Estudiante, Universidad):
    def __init__(self, nombre_estudiante, edad_estudiante, nombre_universidad):
        Estudiante.__init__(self, nombre_estudiante, edad_estudiante)
        Universidad.__init__(self, nombre_universidad)

    def mostrar_informacion(self):
        print(f"Nombre del estudiante: {self.nombre}")
        print(f"Edad del estudiante: {self.edad}")
        print(f"Nombre de la universidad: {self.nombre_universidad}")

# Crear una instancia de la clase Programacion
programacion = Programacion("Juan", 20, "Cenfotec")
# Mostrar la información del estudiante y la universidad
programacion.mostrar_informacion()        
