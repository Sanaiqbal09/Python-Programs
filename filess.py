'''
file = open("student.txt","w")
file.write("Name: Sana\n")
file.write("Age: 24\n")
file.write("Course: Python")
file.close()

file=open("student.txt","r")
content=file.read()
print(content)

file=open("student.txt","r")
content=file.readline()
print(content)



file=open("student.txt","r")
content=file.readlines()
print(content)



file=open("student.txt","a")
file.write("\nHello student")



file=open("student.txt","a")
file.write("\nHello Meera")



file=open("nee.txt","x")
file.write("This is my new file")



file=open("nee.txt","x")
file.write("Is this exist or not")



file=open("employee.txt","w")
file.write("Anu\nRahul\nPriya\nNiya")
file=open("employee.txt","r")
print(file.read())
'''

file=open("employee.txt","a")
file.write("\nDiya")
file=open("employee.txt","r")
print(file.read())

