"""f= open("Day 3/abc.txt","r")
content = f.read()
print(content)
f.close()

f= open("Day 3/dream.txt","w")
f.write("I have a dream.")
f.write("In a world where...")
f.close()

f= open("Day 3/dream.txt","a")
f.write("I am a ....")
f.close()

f= open("Day 3/dream.txt","r")
content = f.read()
print(content)
f.close()
"""
# binary mode
f = open("Day 3/abc.txt", "rb")
content = f.read()
print(content)
f.close()

"""#test mode
f= open("Day 3/test.txt","w")
f.write("This is a test file.")
f.close()

#update mode example
f= open("Day 3/update.txt","r+")
content = f.read()
f.write("Updated content.")
f.close()"""

