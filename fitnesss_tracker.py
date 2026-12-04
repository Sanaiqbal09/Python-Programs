import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Days

days=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

#user input for steps

print("Enter steps for 7 Days: ")
steps=[]

for day in days:
    s=int(input(f"{day}: "))
    steps.append(s)
steps=np.array(steps)

#Calories simple formula
#1 step=steps * 0.04
calories=steps*0.04

#Create DataFrame

data=pd.DataFrame({
    "Day":days,
    "Steps":steps,
    "Calories":calories
})

print("\nFitness Data:\n")
print(data)

#Analysis

print("\nAverage Steps:",np.mean(steps))
print("Total Calories Burned:",np.sum(calories))

#Goal Check
goal=8000
print("\nGoal Analysis (8000 steps): ")
for i in range(len(days)):
    if steps[i] >= goal:
        print(days[i],": Goal Achieved ✅")
    else:
        print(days[i],": Not Achieved ❌")
        
#plot steps graph

plt.plot(days,steps,marker='o')
plt.title("Weekly Steps Count")
plt.xlabel("Days")
plt.ylabel("Steps")
plt.plot(days,steps,marker='o')
plt.axhline(y=8000,linestyle='--')  #goal line
plt.title("Steps Vs Goal")
plt.show()

#plot Calories Graph

plt.bar(days,calories)
plt.title("Calories Burned")
plt.xlabel("Days")
plt.ylabel("Calories")
plt.show()

print("Steps: ",steps)