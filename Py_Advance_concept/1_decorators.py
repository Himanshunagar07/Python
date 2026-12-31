# Decorator is function that tales a function, it create a new functions its body (Wrapper), Then it return that new function
def decorator(func):
    def wrapper():
        print("I am about to execute a function" \
        "....")
        func()
        print("I have executed this function")
    return wrapper
@decorator
def say_hello():
    print("Hello")

say_hello()
# f = decorator(say_hello)
# f()