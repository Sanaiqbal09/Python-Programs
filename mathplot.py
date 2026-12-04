'''
import matplotlib.pyplot as plt

#data

marks = [60,75,80,90,95]


#create graph

plt.plot(marks)

#show graph

plt.show()

'''
'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales)
plt.show()

'''

'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

'''

'''

import matplotlib.pyplot as plt
subject = ["django","Python","React","SQL"]
student = [25,20,18,15]
plt.bar(subject,student)
plt.title("Students by COurse")
plt.xlabel("Course")
plt.ylabel("Number of Students")
plt.show()

'''


'''
import matplotlib.pyplot as plt
products = ["Laptop","Tablet","Keyboard","Mouse"]
sales = [50,80,40,30]
plt.barh(products,sales)
plt.title("Product Sales")
plt.xlabel("Sales")
plt.ylabel("Products")
plt.show()

'''


'''
import matplotlib.pyplot as plt
age = [20,22,25,28,30]
salary = [20000,25000,30000,40000,50000]
plt.scatter(age,salary)
plt.title("Age Vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()

'''


'''
import matplotlib.pyplot as plt
marks = [45,50,55,60,62,65,68,70,72,75,80,85,90,95]
plt.hist(marks, bins=5)
plt.title("Distribution of Marks")
plt.xlabel("Marks")
plt.ylabel("Number of Students")
plt.show()

'''


'''

import matplotlib.pyplot as plt
courses = ["Python","Django","React","SQL"]
students = [30,25,20,15]
plt.pie(students,labels=courses)
plt.title("Students by Course")
plt.show()

'''

'''
import matplotlib.pyplot as plt
courses = ["Python","Django","React","SQL"]
students = [30,25,20,15]
plt.pie(students,labels=courses,autopct="%1.1f%%")
plt.title("Students by Course")
plt.show()

'''



import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales,label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.legend()
plt.show()



'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales,label="Sales")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid()
plt.show()
'''

'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.figure(figsize=(2,3))
plt.plot(months,sales)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

'''

'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales,linestyle=":",marker="^",color="red")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

'''


'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales,color="red")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
'''

'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales,color="blue",linewidth=6)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
'''
'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales,marker="o",markersize=20,color="red")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()
'''


'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.plot(months,sales,color="blue",alpha=0.1)
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

'''

'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
profit = [30,50,40,70,90]
plt.plot(months,sales,color="blue",marker="o",label="Sales")
plt.plot(months,profit,color="red",marker="s",label="Profit")

plt.title("Monthly Sales and profit")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.legend()
plt.show()

'''


'''
import matplotlib.pyplot as plt
months = ["Jan","feb","Mar","Apr","May"]
sales = [100,150,120,180,200]
plt.figure(figsize=(6,4))
plt.plot(months,sales,marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

'''