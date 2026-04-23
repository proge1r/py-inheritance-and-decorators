from Vehicle import Vehicle
from Engine import Engine

class Car(Vehicle, Engine):
    def __init__(self, model, max_speed):
        Vehicle.__init__(self, max_speed)
        self.model = model

    def drive(self):
        print(f"Car {self.model} is driving at {self.max_speed}")
        