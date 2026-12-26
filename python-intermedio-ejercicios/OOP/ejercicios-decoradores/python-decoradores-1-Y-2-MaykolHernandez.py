
def show_arguments(func):
    def wrapper(*args,**kwargs):
        for arg in args:
            print(f"Argumento regular: {arg} \n")
        for key, value in kwargs.items():
            print(f"Argumento: {key} | Valor: {value} \n")
        result = func(*args,**kwargs)
        print(result)
        return result
    return wrapper

def check_arguments(func):
    def wrapper(*args,**kwargs):
            for arg in args:
                if not isinstance(arg, (int, float)):
                    raise ValueError(f"El parametro {arg} no es un numero entero")
            for key, value in kwargs.items():
                if not isinstance(value, (int, float)):
                    raise ValueError(f"El parametro con nombre: {key} y valor: {value} no es un numero entero")
            result = func(*args,**kwargs)
            return result
    return wrapper

@show_arguments
def calculate_total(price, quantity,discount = 0):
    return (price*quantity) - discount

@check_arguments
def IVA_calculation(sell_amount):
    return sell_amount * 0.14

total = calculate_total(100, 3, discount=20)
iva = IVA_calculation(total)

print(f"Total fuera de la funcion: {total}")

print(f"Total de IVA a pagar: {iva}")