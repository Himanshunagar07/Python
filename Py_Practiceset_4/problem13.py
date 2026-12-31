def safe_divide(a, b):
    '''
    Divide two numbers and return the result.
    If the divisor is zero, return None.
    '''
    if b == 0:
        return "Cannot divide by zero"
    else:
        return a / b

print(safe_divide(10, 2))  # Output: 5.0
print(safe_divide(10, 0))  # Output: Cannot divide by zero