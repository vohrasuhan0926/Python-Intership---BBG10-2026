#1.person and student (single inheritance with super()).

class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
class student(person):
    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course
        
    def study(self):
        print(f"{self.name} is studying {self.course}.")    
        
#Test  
student = student("Suahn", 19, "BCA")  
student.study()  
