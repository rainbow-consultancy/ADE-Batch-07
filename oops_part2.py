# Polymorphism

class CalculatorClass1:
    def add(self, num1, num2):
        return num1 + num2

class CalculatorClass2(CalculatorClass1):
    def add(self, num1, num2, num3):
        return num1 + num2 + num3


# cal = CalculatorClass2()
# print(cal.add(10, 20, 30))
# print(cal.add(10, 20))


class Teacher:
    def introduce(self):
        print("I teach students")

class Doctor:
    def introduce(self):
        print("I treat patients")
        
class Engineer:
    def introduce(self):
        print("I build software")
        
people = [Teacher(), Doctor(), Engineer()]

# for p in people:
#    p.introduce() 

# def add(a, b):
#     print(a+b)
    
def add(a, b, c=0):
    print(a+b+c) 


# add(10, 20)
# add(10, 20, 40)
   
   
# Abstraction

from abc import ABC, abstractmethod

class Vehicle(ABC): 
    @abstractmethod
    def start(self):
        pass

class Car(Vehicle):
    def car_model(self):
        print("This is a XUV 7XO model car with 2.5 liter diesel engine")
    
    def start(self):
        print("Car Started")


car = Car()
car.car_model()
   

