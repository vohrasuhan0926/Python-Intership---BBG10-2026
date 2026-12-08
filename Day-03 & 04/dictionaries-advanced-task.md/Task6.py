# 6. Sort employees by salary descending and print top 3
employees = {
    "Riya": 45000,
    "Aman": 72000,
    "Sara": 58000,
    "Kabir": 85000,
    "Zoya": 64000
}
sorted_employees = sorted(employees.items(), key=lambda x: x[1], reverse=True)
top_3 = dict(sorted_employees[:3])
print("6. Top 3 highest paid employees:", top_3)
