def outer():
    count=0
    def inner():
        nonlocal count
        count += 1
        print("inner:",count)

    inner()
    inner()
    print("Outer:", count)
outer()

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