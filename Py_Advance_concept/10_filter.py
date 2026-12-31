# def is_greater_than_9(x):
#     if x<9:
#         return True
#     else:
#         return False

a = [1,3,5,234,34,6578,23,2,5,7,6,43]

new = list(filter(lambda x:x>9, a))
print(new)