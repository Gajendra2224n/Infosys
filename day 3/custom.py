class custom_range():
    def __init__(self, start, stop, step):
        self.start = start
        self.stop = stop
        self.step = step

        if step == 0:
            raise ValueError("Step cannot be zero")

    def __iter__(self):
        return self

    def __next__(self):
        if self.step > 0:
            if self.current <= self.stop:
                value = self.current
                self.current += self.step
                return value
        raise StopIteration

obj1 = custom_range(1, 10, 2)
for i in obj1:
    print(i)
    