print("Checking your age for able or not able for driving.")
age = int(input("Enter your age: "))
match age:
    case 12:
        print("Not able for driving.")
    case 18:
        print("Ready for interview.")
    case _:
        print("You are able to Drive.\nYou can go.")