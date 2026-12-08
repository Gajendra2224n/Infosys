def product(a,b):
    v=a+b
    print(v)

def product(a,b,c):
    p=a*b*c
    print(p)

product(2,5, 3)
"""
The first product() function accepts two arguments.
The second product() function accepts three arguments.
Python does not maintain both definitions of a function with the same name.
When the second product() function is defined, it replaces the first one.
Therefore, product(4, 5, 5) calls the second function.
The function multiplies 4 × 5 × 5 and returns 100.
If product(4, 5) is called, Python raises a TypeError because the active product() function requires three arguments."""