'''

def greet():
    print("Welcome")
greet()

def greet(name):
    print("Hello",name)
greet("Sana")

def add(a,b):
    print(a + b)
add(10,30)

def add(a,b):
    return a + b
print(add(10,20))


def default(name="Student"):
    print("Hello",name)
default()
default("Sana")


'''



'''
#1 Create a function that prints your name.
def greet(name):
    print("Hello",name)
greet("Sana")

#2 Create a function that accepts two numbers and prints their sum.

def sum(a,b):
    print(a + b)
n1=int(input("Enter a number: "))
n2=int(input("Enter another number: "))
sum(n1,n2)

#3 Create a function that accepts a number and returns its square.

def square(n):
    return n ** 2
ns=int(input("Enter a number to square: "))
print(square(ns))

#4 Create a function that accepts a student's name and displays a welcome message.

def student(name="Enter a name!!"):
    print("Hello",name)
data=input("Enter the name: ")
student()
student(data)

#5 Create a function that calculates the total price of two products.

def calcu(t1,t2):
    print(t1 + t2)
calcu(50,40)


'''

'''
#positional arguments
def students(name,age):
    print("Name: ",name)
    print("Age: ",age)
students("sana",24)

#Keyword arguments
def students(name,age):
    print("Name: ",name)
    print("Age: ",age)
students(age=24,name="Sana")

#default argument
def students(name="Student"):
    print("Hello",name)
students()
students("Sana")

#*args
def add_numbers(*numbers):
    print(sum(numbers))

add_numbers(10,20)
add_numbers(30,30,10)
add_numbers(1,2,3,4)
    
'''

'''
#**kwargs

def show_details(**kwargs):
    print(kwargs)
show_details(name="Sana",age=24)


def product_details(**kwargs):
    for key,values in kwargs.items():
        print(key,":",values)
        
product_details(
    name="Flower Bouqet",
    price=499,
    color="Pink",
    occasion="Birthday"
)


#1
def num_key(**kwargs):
    print("\nDETAILS")
    print(kwargs)
    
num_key(name="Sana",age=24,course="Python",place="Kerala")

#2
def display_employee(**kwargs):
    print("\nEMPLOYEE DETAILS")
    for key,values in kwargs.items():
        print(key,":",values)
    
display_employee(name="Niya",salary=50000,course="Python")

#3
def stu_det(**kwargs):
    print("\nSTUDENT DETAILS")
    for key,values in kwargs.items():
        print(key,":",values)
stu_det(Name="Sana",Age=24,Course="Python Django")

#4
def pro_det(**kwargs):
    print("\nPRODUCT DETAILS")
    for key,values in kwargs.items():
        print(key,":",values)
pro_det(Name="Laptop",Price=88000,Brand="Lenovo")
pro_det(Name="Phone",Price=99000,Brand="Iphone")

'''

#Local and Global variable:

#Local:
print("Local Variable:")
def student():
    name="Sana"
    print(name)
student()

#Global
print("\nGlobal Variable:")
name="Sana"
def student():
    print(name)
student()

#Builtin Function
print("\nBuiltin Function:")
#name=input("Enter the Name: ")
#print(name)
numbers=[10,20,70,56,90]
print("length = ",len(numbers))
print("Maximum = ",max(numbers))
print("Minimum = ",min(numbers))
print("Sum = ",sum(numbers))\
    
#User defined:
print("\nUser Defined:")
def greet():
    print("Hello World")
greet()

#Lambda Function
print("\nLambda Function:")
add = lambda a,b : a + b
print(add(10,20))

print("\nANOTHER LAMBDA FUNCTION")
square = lambda x : x * x
print(square(5))
print(square(6))

print("\nCUBE")
cube = lambda x : x ** 3
print(cube(90))

print("\nMultiply 3 numbers:")
num = lambda a,b,c : a * b * c
print(num(10,20,30))

#n=(int(input("Enter the Number: ")))
#add = lambda a : a + n
#print(add(10))

print("\nCOUNT_DOWN:")
def count_down(n):
    if n == 0:
        print("Finished!!")
        return
    print(n)
    count_down(n-1)
count_down(5)

print("\n1 to 5")
def count_down(n):
    if n == 6:
        print("Finished!!")
        return
    print(n)
    count_down(n+1)
    
count_down(1)

print("\nWelcome 3 times:")
def greet(n):
    if n == 4:
        return
    print("welcome")
    greet(n+1)
greet(1)