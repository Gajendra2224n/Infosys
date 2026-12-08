numbers = [10, 20, 30, 40]

my_iter = iter(numbers)

print(next(my_iter))  # 10
print(next(my_iter))  # 20
print(next(my_iter))  # 30
print(next(my_iter))  # 40
print(next(my_iter))  # Raises StopIteration exception


