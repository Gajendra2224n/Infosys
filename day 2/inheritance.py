#Single level Inheritance
class Animal:   
    def __init__(self, name, species):
        self.name = name
        self.species = species

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Species: {self.species}")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")
        self.breed = breed

    def display_info(self):
        super().display_info()
        print(f"Breed: {self.breed}")

    def bark(self):
        print(f"{self.name} is barking!")

dog1 = Dog("Buddy", "Golden Retriever")
dog1.display_info()
dog1.bark()