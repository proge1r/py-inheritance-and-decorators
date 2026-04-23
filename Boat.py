from Vehicle import Vehicle
from Engine import Engine

class Boat(Vehicle, Engine):
    def __init__(self, boat_type, max_speed):
        Vehicle.__init__(self, max_speed)
        self.boat_type = boat_type

    def drive(self):
        print(f"Boat of type {self.boat_type} is sailing at {self.max_speed}")