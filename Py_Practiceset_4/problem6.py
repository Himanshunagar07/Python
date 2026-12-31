# def Square(numbers):
#     squared =list(map(lambda x : x**2,numbers))
#     print(squared)

# numbers = list(map(int, input("Enter numbers separated by space: ").split()))
# Square(numbers)
square = lambda x:x**2
list1 = [1,2,3,4,5]
print(list(map(square,list1)))