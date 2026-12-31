my_set = {1, 2, 3, 3, 4}
print(my_set)  # Output: {1, 2, 3, 4} - duplicates are removed

my_set.add(5)
print(my_set)  # Output: {1, 2, 3, 4, 5}
my_set.remove(2)
print(my_set)  # Output: {1, 3, 4, 5}
print(4 in my_set)  # Output: True
a = {1, 2, 3}
b = {3, 4, 5}

c =a.union(b)

d = a.intersection(b)

e = a.difference(b)
print(c,d,e)