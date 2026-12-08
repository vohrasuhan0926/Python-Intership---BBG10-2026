# 6. Second largest number without using max() or min()
nums = [45, 89, 12, 95, 67, 95, 34]
largest = float('-inf')
second_largest = float('-inf')
for n in nums:
    if n > largest:
        second_largest = largest
        largest = n
    elif n > second_largest and n != largest:
        second_largest = n
print("6. Second largest:", second_largest)