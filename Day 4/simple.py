try:
    a=10
    b=0
    c=a/b
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

#importance of exception handling
print("Exception handling is important to prevent the program from crashing when an error occurs.")

"""Types of error are:
1. ZeroDivisionError
2. TypeError
3. ValueError
4. FileNotFoundError
5. IndexError
6. floating point error:-
"""


""" index error:-"""
try:
    lst = [1, 2, 3]
    print(lst[5])
except IndexError:
    print("Error: Index is out of bounds.")

""" value error:-"""
try:
    x = int("abc")
except ValueError:
    print("Error: Invalid value for conversion to integer.")

"""IOerror:-"""
try:
    with open("nonexistent_file.txt", "r") as f:
        content = f.read()
except FileNotFoundError:
    print("Error: File not found.")

#finally kya hai
finally:
    print("This block is always executed, regardless of whether an exception occurred.")

