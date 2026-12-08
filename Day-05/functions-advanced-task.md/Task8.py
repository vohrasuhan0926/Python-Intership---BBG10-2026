# 8. Decorator 'require_positive' to validate positive arguments
def require_positive(func):
    def wrapper(*args, **kwargs):
        for arg in args:
            if arg <= 0:
                print(f"8. Error: All arguments must be positive numbers! Invalid input: {arg}")
                return None
        return func(*args, **kwargs)
    return wrapper

@require_positive
def divide(a, b):
    return a / b

print("8. Valid divide(20, 4):", divide(20, 4))
divide(20, 0)
divide(-5, 2)