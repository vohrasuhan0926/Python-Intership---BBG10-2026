#4.Employee class with private salary and Getter / setter methods.

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.__salary = salary
        
    def get_salary(self):
        return self.__salary
    
    def set_salary(self,new_salary):
        if new_salary >self.__salary:
            self.__salary = new_salary
            print(f"Salary updated for {self.__salary}.")

        else:
            print("Invalid update:New salary must be higher than current salary.")
        
emp=Employee("John",50000)
print("Initial salary:",emp.get_salary())

emp.set_salary(35000)  # valid increase
emp.set_salary(28000) #invalid decrease
print("Final salary:",emp.get_salary())