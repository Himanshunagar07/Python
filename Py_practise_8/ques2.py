with open('tasks.txt', "w") as f:
    f.write("line 1\n")
    f.write("line 2\n")
    f.write("line 3\n")

with open('tasks.txt', "a") as f:
    f.write("Task Completed!")

with open('tasks.txt', "r") as f:
    for line in f.readline():
        print(line) 