from Car import Car
from Boat import Boat

class AmphibiousVehicle(Car, Boat):
    def __init__(self, model, max_speed, boat_type, is_on_land=True):
        Boat.__init__(self, boat_type, max_speed)
        Car.__init__(self, model, max_speed)
        self.is_on_land = is_on_land
        
    def drive(self):
        if self.is_on_land:
            Car.drive(self)
        else:
            Boat.drive(self)
