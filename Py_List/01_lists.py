marks = [85, 92, 78, 96, 88]
mixed = [43, "hello", 3.14, True, 2.9]

print(marks[0])
print(mixed[1])
print(marks[2:4])
print(mixed[3:-1])

for i in range(len(marks)):
    print(marks[i])

marks.append(72)
print(marks)
marks.remove(78)
print(marks)
marks.pop()
print(marks)
marks.sort()
print(marks)
marks.reverse()
print(marks)
