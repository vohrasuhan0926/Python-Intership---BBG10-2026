#4. Bird , Airplane , and Drone (Duck Typing).

class Bird:
    def fly(self):
        print("Bird flaps its wings and flies in the sky.")

class Airplane:
    def fly(self):
        print("Airplane uses jet engines to fly at high altitude.")

class Drone:
    def fly(self):
        print("Drone spins four propellers and hovers in the air.")

def start_flight(flying_object):
    flying_object.fly()

# Test
start_flight(Bird())
start_flight(Airplane())
start_flight(Drone())
