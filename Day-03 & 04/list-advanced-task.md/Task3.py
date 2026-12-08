# 3. Remove duplicates while keeping original order (without set())
random_nums = [12, 45, 12, 89, 34, 45, 67, 89, 90, 23, 34, 56, 78, 10, 90]
unique_nums = []
for num in random_nums:
    if num not in unique_nums:
        unique_nums.append(num)
print("3. Without duplicates:", unique_nums)