# while True:
#     try:
#         a = int(input("Enter number 1: "))
#         b = int(input("Enter number 2: "))
#         print(f"The division is {a/b}")
#     except ValueError:
#         print("Please don't perform bad typecast")
#     except ZeroDivisionError:
#         print("Hey dont devide by 0")
#     except Exception as e:
#         print("Unknown error accured!", e)


a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))
if b==0:
    raise ValueError("Please dont divide by 0")


print(f"The division is {a/b}")