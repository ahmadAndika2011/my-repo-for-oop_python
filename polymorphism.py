"""
    Polymorphism
"""
class Button:
    def __init__(self, name):
        self.name = name

    def btn(self):
        return f"{self.name} btn"

class Television(Button):
    def btn(self):
        return f"{self.name} is On"

class Car(Button):
    def btn(self):
        return f"{self.name} is Ready"

class VideoGame(Button):
    def btn(self):
        return f"{self.name} is already play"
    
list_items = [
    Television("Television"),
    Car("Car"),
    VideoGame("Video Game"),
]

for item in list_items:
    print(item.btn())
    """  Output is  """
    """
        Television is On
        Car is Ready
        Video Game is already play
    """

"""
    Duck Typing
"""
class Motorcycle:
    def start(self):
        return "Motor is Start"

class Helicopter:
    def start(self):
        return "Helicopter is Start"

class AirPlane:
    def start(self):
        return "Air Plane is Start"
    
def vehicle(c_vehicle):
    return c_vehicle.start()

list_vehicle = [
    Motorcycle(),
    Helicopter(),
    AirPlane(),
]

for vehicle_item in list_vehicle:
    print(vehicle(vehicle_item))
    """  Output is  """
    """
        Motor is Start
        Helicopter is Start
        Air Plane is Start
    """

"""
    Abstract Base Class
"""
from abc import ABC, abstractmethod
class Vehicle(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def start(self):
        return f"{self.name}" # We Must Implementation this in child Class too
    
class Car(Vehicle):
    def start(self):
        return f"{self.name} is Start"

car_1 = Car("Skyline Gtr 34")
print(car_1.start()) #? Output is "Skyline Gtr 34 is Start"