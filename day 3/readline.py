with open("Day 3/abc.txt", "r") as f:
    content = f.readline()
    print(content)
    while content:
        print(content.strip())
        content=f.readline()