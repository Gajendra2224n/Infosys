"""User-defined exception for handling specific error cases."""
import re


class CustomError(Exception):
    def __init__(self, message):
        self.message = message
        super().__init__(self.message) 
        #super():super() is a built-in Python function used inside a child 
        # class to call methods (most commonly __init__) from its parent class.

def check_value(x):
    if x < 0:
        raise CustomError("Value cannot be negative.")
    elif x>100:
        raise CustomError("Value cannot be greater than 100.")
    return x

try:
    num=int(input("Enter a number: "))
    result = check_value(num)
    print(f"Valid value entered: {result}")
except CustomError as e:
    print(f"Error: {e.message}")
except ValueError:
    print("Error: Please enter a valid integer.")