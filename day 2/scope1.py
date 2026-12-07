"""global count
count = 0

def add():

    count += 1

add()
add()
print(count)
"""
count = 0

def add():
    global count #USED LOCAL VARIABLE AS A 
    count += 1

add()
add()
print(count)