def my_decorator(func):
    def wrapper():
        print("before the function is called.")
        func()
        print("after the function is called.")
    return wrapper

@my_decorator
def say_hello():
    print("Hello!")

"""explain the program
This program demonstrates the use of a decorator in Python. 
The `my_decorator` function is a decorator that takes another function as an argument and returns a new function (`wrapper`) 
that adds additional behavior before and after the original function is called. The `@my_decorator` syntax is a shorthand for a
pplying the decorator to the `say_hello` function. When `say_hello()` is called, it will first print "before the function is called.", 
then print "Hello!", and finally print "after the function is called."


ye program decorator ka use demonstrate karta hai. 
`my_decorator` function ek decorator hai jo kisi bhi function ko argument ke roop mein leta hai aur ek naya function (`wrapper`) return karta hai 
jo original function ke call ke pehle aur baad mein additional behavior add karta hai. `@my_decorator` syntax ek shorthand hai
decorator ko `say_hello` function par lagane ke liye. Jab `say_hello()` ko call kiya jata hai, toh yeh pehle "before the function is called." print karta hai,
phir "Hello!" print karta hai, aur akhir mein "after the function is called." print karta hai."""