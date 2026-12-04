#Encapsulation

'''
class Driver:
    def __init__(self,name,earning):
        self.name=name
        self.__earning=earning
        
    def show_earning(self):
        print("Earning: ",self.__earning)
        
    def add_earning(self,amount):
        self.__earning += amount
        
driver1=Driver("Rahul",500)
driver1.add_earning(200)
driver1.show_earning()

'''

'''
class student:
    def __init__(self,mark):
        self.__mark=mark
    
    def set_mark(self,mark):
        self.__mark=mark
        
    def get_mark(self):
        return self.__mark
    
student=student(80)
print(student.get_mark())
student.set_mark(90)
print(student.get_mark())
        
'''
'''
class bankaccount:
    def __init__(self,balance):
        self.__balance=balance
        
    def deposit(self,amount):
        self.__balance += amount
        
    def get_balance(self):
        return self.__balance
bankaccount=bankaccount(1000)
bankaccount.deposit(500)
print(bankaccount.get_balance())
'''   


#Inheritance


'''
class Vehicle:
    def start(self):
        print("Vehicle is starting")
        
    def stop(self):
        print("Vehicle is stopping")
        
class Car(Vehicle):
    def drive(self):
        print("car is driving")
        
class Bike(Vehicle):
    def ride(self):
        print("Bike is riding")
        
car = Car()
bike = Bike()

car.start()
car.drive()
car.stop()

print("------------")

bike.start()
bike.ride()
bike.stop()


'''


#polymorphism

'''
class Dog:
    def sound(self):
        print("Dog Barking")
        
class Cat:
    def sound(self):
        print("Cat meows")
        
dog=Dog()
cat=Cat()

dog.sound()
cat.sound()

'''


#Abstraction

from abc import ABC, abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
    
class UPI(Payment):
    def pay(self,amount):
        print("Paid",amount,"using UPI")
        
class Card(Payment):
    def pay(self,amount):
        print("Paid",amount,"using Card")
        
p1=UPI()
p1.pay(1000)

p2=Card()
p2.pay(2000)