

f = open("notes.txt", "w")

string = '''Learning Python is fun!.'''
f.write(string)
f.close()

f = open("notes.txt", "r")
content = f.read()
print(content)