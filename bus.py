class Vehicle: # parent class / super class
    def __init__(self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage

class Bus(Vehicle): # child class/ sub class
  def __int__(self):
       print(" I am a child class ")

obj = Bus('Volvo ',180,12)
print(" Name of the Vehicle :", obj.name)
print(" Maximum_speed: ", obj.max_speed)
print(" Mileage: ", obj.mileage)