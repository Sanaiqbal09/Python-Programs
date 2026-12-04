#1
'''
class Student:
    def __init__(self,name,mark):
        self.name = name
        self.mark = mark
        
    def display(self):
        print("Name: ",self.name)
        print("Mark: ",self.mark)
        
s1 = Student("Anu",85)
s2 = Student("Rahul",92)
s1.display()
s2.display()
'''

#2
'''
class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width
        
    def area(self):
        return self.length * self.width
    
    def perimeter(self):
        return 2 * (self.length + self.width)
    
r = Rectangle(10,5)
print("Area: ",r.area())
print("Perimeter: ",r.perimeter())
'''

#3
'''
class Calculator:
    def __init__(self,a,b):
        self.a = a
        self.b = b
        
    def addition(self):
        return self.a + self.b
    
    def subtract(self):
        return self.a - self.b
    
    def multiply(self):
        return self.a * self.b
    
    def division(self):
        if self.b == 0:
            return "Cannot divide by zero"
        return self.a / self.b
    
c = Calculator(20,0)
print("Addition: ",c.addition())
print("Subtraction: ",c.subtract())
print("Product: ",c.multiply())
print("Division: ",c.division())
'''

#4
'''
class Employee:
    company ="Acadeno Technologies"
    def __init__(self,name):
        self.name=name
        
    def display(self):
        print(self.name,"works at",Employee.company)
        
e1=Employee("Arun")
e2=Employee("Meera")
e1.display()
e2.display()
'''

#Part 2 - Encapsulation
#5
'''
class BankAccount:
    def __init__(self,balance):
        self.__balance = balance
        
    def deposit(self,amount):
        if amount > 0:
            self.__balance += amount 
            print("Deposit Successful")
        else:
            print("Invalid Deposit")
        
    def withdraw(self,amount):
        if 0 < amount <= self.__balance:
            self.__balance  -= amount
            print("Withdrawal successful")
        else:
            print("Insufficient balance or invalid amount")
    
    def check_balance(self):
        print("Balance: ",self.__balance)
        
account=BankAccount(1000)
account.deposit(500)
account.withdraw(2000)
account.check_balance()      
'''

#6
'''
class Student:
    def __init__(self,name,marks):
        self.name=name
        self.__mark=marks
        
    def update_mark(self,value):
        if 0 <= value <= 100:
            self.__mark = value
            print("Marks updated")
        else:
            print("Invalid marks")
            
    def show_marks(self):
        print(self.name,"scored",self.__mark)   
        
s=Student("Sana",88)
s.show_marks()
s.update_mark(96)
s.show_marks()
s.update_mark(105)  
'''

#part 3 - Inheritance
#7 Create a Vehicle parent class with brand and year. Create a Car child class with an additional doors attribute. Use super().
'''
class Vehicle:
    def __init__(self,brand,year):
        self.brand = brand
        self.year = year
        
    def show_vehicle(self):
        print("Brand: ",self.brand)
        print("Year: ",self.year)
        
class Car(Vehicle):
    def __init__(self, brand, year,doors):
        super().__init__(brand, year)
        self.doors = doors
        
    def display(self):
        self.show_vehicle()
        print("Doors",self.doors)
        
car=Car("Toyota",2024,4)
car.display()
'''

#8Problem: Create Person as a parent class. Teacher and Student inherit from it and add subject and course respectively.
'''
class Person:
    def __init__(self,name):
        self.name=name
        
class Teacher(Person):
    def __init__(self, name,subject):
        super().__init__(name)
        self.subject=subject
        
    def display(self):
        print("Teacher: ",self.name)
        print("Subject: ",self.subject)
        
class Student(Person):
    def __init__(self, name,course):
        super().__init__(name)
        self.course=course
        
    def display(self):
        print("Student: ",self.name)
        print("Course: ",self.course)
        
t=Teacher("Ravi","Python")
s=Student("Maya","Full Stack")
t.display()
s.display()
'''

#Part 4 - Polymorphism
#9
'''
class Animal:
    def sound(self):
        print("Animal Sound")
    
class Dog(Animal):
    def sound(self):
        print("Dog barks")
        
class Cat(Animal):
    def sound(self):
        print("Cat meows")
        
class Cow(Animal):
    def sound(self):
        print("Cow moos")
        
animals=[Dog(),Cat(),Cow()]
for animal in animals:
    animal.sound()
    
'''

#PArt 5 -Abstraction
#11
'''
from abc import ABC ,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
        
    def area(self):
        return 3.14 * self.radius ** 2
     
class Rectangle(Shape):
    def __init__(self,length,width):
        self.length = length
        self.width = width
        
    def area(self):
        return self.length * self.width
    
shapes = [Circle(5),Rectangle(4,6)]
for shape in shapes:
    print("Area: ",shape.area())
    
'''

#Part 6 - Combined OOP Challenges
#13 Employee Management System 
'''
from abc import ABC, abstractmethod
class Employee(ABC):
    def __init__(self,name,salary):
        self.name = name
        self.__salary = salary
        
    def get_salary(self):
        return self.__salary
    
    def set_salary(self,amount):
        if amount > 0:
            self.__salary = amount
            
    @abstractmethod
    def calculate_bonus(self):
        pass
    
class Developer(Employee):
    def calculate_bonus(self):
        return self.get_salary() * 0.10
class Manager(Employee):
    def calculate_bonus(self):
        return self.get_salary() * 0.20
    
staff = [Developer("Arun",30000),Manager("Meera",50000)]
for person in staff:
    print(person.name)
    print("Salary: ",person.get_salary())
    print("Bonus: ",person.calculate_bonus())   
'''

 #BANK ACCOUNT MANAGEMENT SYSTEM
 #Create a simple bank account management system using Python classes and objects.
 
'''
from abc import ABC, abstractmethod

#1.Abstraction
class Account(ABC):
    @abstractmethod
    def withdraw(self,amount):
        pass
    
#2.Inheritance
class BankAccount(Account):
    def __init__(self,name,balance):
        self.__name=name
        
        #Encapsulation
        self.__balance=balance
        
    def deposit(self,amount):
        self.__balance += amount
        print("Amount deposited: ",amount)
        
    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn: ",amount)
            
        else:
            print("Insufficient balance")
            
    def display_details(self):
        print("Account Holder:",self.__name)
        print("Balance:",self.__balance)
        
#3.Inheritance
class SavingsAccount(BankAccount):
    def display_details(self):
        print("Saving Account Details")
        super().display_details()
        
#creating object
account = SavingsAccount("Anu",5000)
account.display_details()
account.deposit(1000)
account.withdraw(2000)
account.display_details()        

'''

#Online Payment System Create an online payment system using Encapsulation, Abstraction, Inheritance, and Polymorphism. Create a parent Payment class with a common pay() operation. Create UPI, CreditCard, and CashPayment child classes. Each payment type should implement pay() differently. Keep important payment information protected.  
from abc import ABC, abstractmethod
#1.Abstraction
class Payment(ABC):
    def __init__(self,amount):
        self.__amount = amount
        
    @abstractmethod
    def pay(self):
        pass
    
    def get_amount(self):
       return self.__amount
    
#2 Inheritance
#3 Encapsulation
class UPI(Payment):
    def __init__(self, amount,upi_id):
        super().__init__(amount)
        self.__upi_id = upi_id
        
    def pay(self):
        print("UPI Payment Successful")
        print("UPI ID: ",self.__upi_id)
        print("Amount: ",self.get_amount())
        
class CreditCard(Payment):
    def __init__(self, amount,card_number):
        super().__init__(amount)
        self.__card_number = card_number
        
    def pay(self):
        print("Credit card Payment Successful")
        print("Card Number: ","XXXX-XXXX-XXXX-1234")
        print("Amount: ",self.get_amount())
        
class CashPayment(Payment):
    def pay(self):
        print("Cash Payment Successful")
        print("Amount: ",self.get_amount())
        
#polymorphism
payments=[
    UPI(1000,"anu@upi"),
    CreditCard(2000,"1234567812341234"),
    CashPayment(500)
]
for payment in payments:
    payment.pay()
    print("-----------------------")