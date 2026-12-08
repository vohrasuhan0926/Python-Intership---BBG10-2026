#2.Employee Developer , and Designer (Method Overriding + super() ).

class Employee:
    def calculate_salary(self):
        return 30000

class Developer(Employee):
    def calculate_salary(self):
        base = super().calculate_salary()
        return base + 10000  # Developer bonus

class Designer(Employee):
    def calculate_salary(self):
        base = super().calculate_salary()
        return base + 7000   # Designer bonus

# Test
dev = Developer()
des = Designer()
print("Developer Salary:", dev.calculate_salary())
print("Designer Salary:", des.calculate_salary())