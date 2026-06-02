
class Vehicle:
    def start(self):
        print("Vehicle starts")

class Car(Vehicle):
    def start(self):
        print("Car starts with key")

class Bike(Vehicle):
    def start(self):
        print("Bike starts with self-start")

# Creating objects
car = Car()
bike = Bike()

# Polymorphism
car.start()
bike.start()