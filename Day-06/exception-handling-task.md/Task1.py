#1.Write a function safe_division(a, b) that returns the result of a / b and handles both ZeroDivisionError and TypeError separately with two different, clear error messages.

def safe_division(a, b):
    try:
        return a/b
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."
    except TypeError:
        return "Error: Both arguments must be numbers."
    
print(safe_division(10,2))
print(safe_division(10,0))
print(safe_division(10,"a"))