# 6. Recursive function for sum of numbers from 1 to n
def recursive_sum(n):
    if n <= 1:
        return n
    return n + recursive_sum(n - 1)

print("6. Recursive sum (1 to 10):", recursive_sum(10))