class car:
    def __init__(self, brand, model): # what is init=> it is a special method in Python classes that is automatically called when an object of the class is created
        self.brand = brand
        self.model = model

    def describe(self):
        print(self.model, self.brand)

car1= car("Toyota", "Camry")
car1.describe()

car2=car("Honda", "Civic")
car2.describe()

car3 = car("Ford", "Mustang")
car3.describe()