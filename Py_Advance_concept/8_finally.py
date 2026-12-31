def divide(a, b):
    try:
        c= a/b
        print(c)
    except Exception as e:
        print(e)
        return None

# This is always executed no matter if try completely execute or not
    finally:
        print("This is always executed")

a = int(input("Enter number1:"))
b = int(input("Enter number2:"))
divide(a, b)
