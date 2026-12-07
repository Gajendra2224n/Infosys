
# A namespace is a collectionof the names and objects they point to.
""" every name (variable, function) live in a namespace
python stores a namspacelike a dictionary

four type of name space 

local, enclosing, global, built-in

local- inside a function 
       created:- when the function is called
       ends:- when the function returns

enclosing:- in nested functions, the namespace of the enclosing function
global:- at the top level of a module
built-in:- contains the built-in functions and exceptions"""

"""x="global"

def outer():
    x="enclosing"
    def inner():
        x="local"
        print(x)
    inner()
    print(x)
outer()
print(x)
print(len("python"))

"""
"""n= 1
def fed():
    global n
    n+=1
    print(n)
fed()"""


"""def fed():
    y=5 
    return y
y = fed()
print(y)"""

"""def outer():
    z = 10
    def inner():
        nonlocal z
        z = 20
    inner()
    print(z)
"""
a=2
def fed():
    global a
    print(a)
fed()