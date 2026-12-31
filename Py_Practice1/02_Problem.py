# day = int(input("Enter the number of day: "))

# match day:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case 4:
#         print("Thursday")
#     case 5:
#         print("Friday")
#     case 6:
#         print("Saturday")
#     case 7:
#         print("Sunday")

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
operation = input("Enter the operation (+, -, *, /): ") 

match operation:
    case '+':
        print("Addition of numbers is: ",num1+num2)
    case '-':
        print("Subtraction of numbers is: ",num1-num2)
    case '*':
        print("Multipilcation of the numbers is: ",num1*num2)
    case '/':
        print("Division of the numbers is: ",num1/num2)
