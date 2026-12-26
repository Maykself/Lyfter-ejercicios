# Product and Inventory classes to manage products and calculate total inventory value

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def get_total_value(self):
        total_value = 0
        for product in self.products:
            total_value += product.price * product.quantity
        return total_value

    def display_inventory(self):
        for product in self.products:
            print(f"Product: {product.name}, Price: {product.price}, Quantity: {product.quantity}")


product1 = Product("Laptop", 1000, 5)
product2 = Product("Smartphone", 500, 10)
product3 = Product("Tablet", 300, 7)

inventory = Inventory()
inventory.add_product(product1)
inventory.add_product(product2)
inventory.add_product(product3)
inventory.display_inventory()
inventory_value = inventory.get_total_value()
print("Total inventory value:", inventory_value)