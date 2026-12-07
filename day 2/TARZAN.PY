class human():
    def __init__(self, name, age, height):
        self.name = name   #self is used to represent the current instance of a class.
        self.age = age      #It allows us to access instance variables and methods within the class.
        self.height = height

def display_info(self):
    print(f"Name: {self.name}")
    print(f"Age: {self.age}")
    print(f"Height: {self.height}")

person = human("Tarzon", 30, 175)

display_info(person)
hasattr(person, "cars")


