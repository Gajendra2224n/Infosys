with open('Day 3/abc.txt', 'w+') as f:
    f.write('there once was a ship, and the name of the ship was the Billy of Tea?')
    f.seek(0)
    content = f.read()
    print(content)