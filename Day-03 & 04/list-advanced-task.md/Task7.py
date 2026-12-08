# 7. Print employee names with salaries using zip()
employees = ["Riya", "Aman", "Sara", "Kabir"]
salaries = [35000, 42000, 38000, 45000]
print("7. Employee Salaries:")
for emp, sal in zip(employees, salaries):
    print(f"   {emp}: Rs.{sal}")
    