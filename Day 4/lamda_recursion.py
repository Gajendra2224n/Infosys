"""# Create a python use both lamda function and recursion to perform a specific task. Define lambda function that checks if the number is even
is_even = lambda x: x % 2 == 0

# Define a recursive function to check if a list of numbers contains only even numbers
def all_even(numbers):
    if numbers<=0:
        return 0
    if is_even(numbers):
        return numbers + all_even(numbers-1)
    else:
        return all_even(numbers-1)

n=10
result = all_even(n)
print(f"Sum of even numbers from 1 to {n}: {result}")"""

# in one line
sum_even = lambda n: 0 if n <= 0 else n + sum_even(n - 1)
n=10
print(f"Sum of even numbers from 1 to {n}: {sum_even(n)}")