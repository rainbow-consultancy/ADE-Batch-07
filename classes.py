# class 

# Casing Style
# Camel Casing -> myFirstProgram
# Pascal Casing -> MyFirstProgram
# Snake Casing -> my_first_programe

# Syntax
# class MyFirstClass:
#     code


class Person:
    name = "Sandeep"

# p1 = Person()
# print(p1.name)

class Person:
    def greet(self):
        return "Hey Sandeep, howdy!"
  

# p1 = Person()
# print(p1.greet())
    
    
class Person:
    def __init__(self, name: str):
        print("Hey, i'm the contructur method...")
        self.name = name
        
    def greet(self):
        return f"Hey {self.name}, howdy!"
    

# p1 = Person("Sandeep")
# print(p1.greet())

# p2 = Person("Deepak")
# print(p2.greet())


class Student:
    def __init__(self, name: str, age: int):
        self.stu_name = name
        self.stu_age = age
    
    def show_student(self):
        return f"Name: {self.stu_name}\nAge: {self.stu_age}"      


# s1 = Student("Lokesh", 15)
# print(s1.show_student())  

# s2 = Student("Harish", 13)
# print(s2.show_student())  

class Calculator:
    def add(self, a, b):
        return a+b
    
    def sub(self, a, b):
        return a-b
    
# cal = Calculator()
# print(cal.sub(30, 9))


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance
    
    def deposit(self, amount: int):
        self.balance += amount
        print("Deposited:", amount) 
    
    def withdraw(self, amount: int):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdraw:", amount)

        else:
            print("insufficient Funds")
    
    def show_balance(self):
        print("Current Balance:", self.balance)      
        
cus1 = BankAccount("Sandeep", 0)
cus1.deposit(2000)
cus1.withdraw(1000)
cus1.show_balance()       
print("-------------------------")
cus2 = BankAccount("Lokesh", 20000)
# cus2.deposit()
cus2.withdraw(1000)
cus2.show_balance()      
