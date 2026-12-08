import functools
# 5. Find largest number using functools.reduce() without max()
numbers = [45, 89, 12, 95, 67, 34]
largest_num = functools.reduce(lambda a, b: a if a > b else b, numbers)
print("5. Largest number:", largest_num)