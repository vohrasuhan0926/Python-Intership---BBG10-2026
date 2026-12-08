#3.circle class with @property for area and circumference.

import math

class Circle:
    def __init__(self,radius):
        self.radius = radius
        
    @property
    def area(self):
        return round(math.pi * (self.radius ** 2), 2)
    
    @property
    def circumference(self):
        return round(2 * math.pi * self.radius, 2)
    
circle = Circle(5)
print("Area:", circle.area)
print("Circumference:", circle.circumference)
