import time
# 7. Decorator 'timer' to measure execution time in seconds
def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"7. Execution time of {func.__name__}: {end_time - start_time:.6f} seconds")
        return result
    return wrapper

@timer
def sum_million():
    return sum(range(1, 1000001))

print("   Sum result:", sum_million())