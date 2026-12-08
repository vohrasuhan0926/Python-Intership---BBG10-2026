#1.Car class with display_info method to show brand, model, and year of the car.

class Car:
    def  __init__(self,brand,model,year):
        self.brand = brand
        self.model = model
        self.year = year
        
    def display_info(self):
        print(f"This car is a {self.year} {self.brand} {self.model}.")
        
car1 = Car("Toyota","Camry",2020)
car2 = Car("Honda","Civic",2019)
car3 = Car("Ford","Mustang",2021)

car1.display_info()
car2.display_info()
car3.display_info()
