# create a car class with the properties:- model, brand, fuel, price
# also add two methods : one to display cars details and another to calculate the price after applying a discount
class Car:
    def __init__(self, model, brand, fuel, price):
        self.model = model
        self.brand = brand 
        self.fuel = fuel
        self.price = price  

    def display_info(self):
        print(f"model:{self.model}")
        print(f"brand:{self.brand}")
        print(f"fuel:{self.fuel}")
        print(f"price:{self.price}")

    def calculate_discount(self, discount):
        return self.price - (self.price * discount)
    
c1= Car("Camry", "Toyota", "Gasoline", 10000)
c1.display_info()
print(f"Discounted price: {c1.calculate_discount(0.10)}")

c2 = Car("Accord", "Honda", "Diesel", 28000)
c2.display_info()
print(f"Discounted price: {c2.calculate_discount(0.1)}")
