# OOPS - Object Oriented Programming

# 1. Encapsulation

# There like 3 types of variables

# name = "sandeep" # global variable

def unknown():
    return name

# print(unknown())

# -> public variable / local variable


def public_func():
    global name 
    name = "Python"
    return name


# print(public_func())
# print(name) #  you can't access this variable


# private variable

class BankAccount:
    def __init__(self, balance, owner):
        self.__balace = balance # private variable
        self.owner = owner  # local variable
        
    def deposit(self, amount):
        self.__balace += amount 
        
    def get_balance(self):
        return self.__balace
    
# acc = BankAccount(2000, "Sandeep")
# print(acc.owner)
# # print(acc.__balace) # you can't access private var like this
# print(acc.deposit(30000))
# print(acc.get_balance())


# Inheritance
# Parent Class/Base Class
# Child Class/Derived Class

# single inheritance
class Animal:  # parent class
    def speak(self):
        print("Animal Speaks")

class Dog(Animal): # child class
    def sound(self):
        print("Dog Barks")

tommy = Dog()
tommy.sound()
tommy.speak()

# multi-level inheritence
class Animal:  # parent class
    def speak(self):
        print("Animal Speaks")

class Dog(Animal): # child class / parent class
    def sound(self):
        print("Dog Barks")

class Puppy(Dog): # child class
    def weep(self):
        print("puppy weep's")
    
pup = Puppy()
pup.speak()
pup.sound()
pup.weep()

# multiple inheritance

class Father: # parent class
    def money(self):
        print("Father has 2 Cr")

class Mother: # parent class
    def complex(self):
        print("Mother owns a commercial complex")
        
class child(Father, Mother):
    pass


ch = child()
ch.money()
ch.complex()




