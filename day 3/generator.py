def fibonacci(n):
    a, b = 0, 1
    while a < n:
        yield a  #yield -> returns a value and pauses the function
        a, b = b, a + b

    fib = fibonacci(10)
    for num in fib:
        print(num)

#difference between return and yeild
# return -> returns a value and terminates the function
# yield -> returns a value and pauses the function, allowing it to be resumed later

  