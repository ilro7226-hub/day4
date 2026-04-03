class Human:
    height = 170
    satiety = 50


class Student(Human):
    d = 2


class Worker(Human):
    Satiety = 100


nick = Student()
ann = Worker()
print(nick.height)
print(ann.satiety)

class Computer:
    def __init__(self):
        super().init()
        self.memory = 128

class Display:
    def __init__(self):
        super().init()
        self.resolution = "4k"

class SmartPhone(Display, Computer):
    def print_info(self):
        print(self.resolution)
        print(self.memory)

iphone = SmartPhone()
iphone.print_info()



class Engine:
    def start(self):
        print("Engine is starting")

class ElectricVehicle:
    def charge(self):
        print("Charging the electric vehicle")

class HybridCar(Engine, ElectricVehicle):
    def drive(self):
        print("Hybrid car is driving")

car = HybridCar()
car.start()
car.charge()
car.drive()
