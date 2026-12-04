try:
    num=int(input("Enter the number: "))
    result = 100/num
    print(result)
except ValueError:
    print("Please enter a valid number!")
except ZeroDivisionError:
    print("Number cannot be Zero!")
    
    
    
try:
    result = "10" + 2
except TypeError:
    print("Cannot add a string and integer!")
'''    
try:
    print(total)
except NameError:
    print("Variable is not defined!")
'''    
    
try:
    numbers=[10,20,30]
    print(numbers[5])
except IndexError:
    print("Index is out of range")
    
    
try:
    student={"Name":"Sana","Age":24}
    print(student["Course"])
except KeyError:
    print("key not defined!")
    
    
try:
    number=10
    number.append(20)
except AttributeError:
    print("this object doesn't have this method")
    
    
code="if True:\nprint('helo')"
try:
    exec(code)
except IndentationError:
    print("Incorrect Indentation!")    
    
    
code="if True print('Helo')"
try:
    exec(code)
except SyntaxError:
    print("Syntax Error!!")
    
import math
try:
    print(math.exp(1000))
except OverflowError:
    print("Numeric result is too large!")