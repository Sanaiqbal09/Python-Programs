import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#subject

subjects=["Maths","Physics","Chemistry","English","CS"]

#User input

hours=[]
scores=[]
print("Enter hours and score for each subject: ")

for sub in subjects:
    h=float(input(f"{sub} hours: "))
    s=int(input(f"{sub} score: "))
    hours.append(h)
    scores.append(s)
    
hours=np.array(hours)
scores=np.array(scores)

#Efficiency = score / hours
efficiency=scores/hours

#Best and worst subject
best=np.argmax(efficiency)
worst=np.argmin(efficiency)

#Grade
grades=[]
for s in scores:
    if s >= 90:
        grades.append("A")
    elif s >= 75:
        grades.append("B")
    elif s >= 50:
        grades.append("C")
    else:
        grades.append("Fail")
        

#Create DataFrame

data=pd.DataFrame({
    "Subject":subjects,
    "Hours":hours,
    "Score":scores,
    "Efficiency":efficiency,
    "Grade":grades
})

#sort by score

data=data.sort_values("Score",ascending=False)

print("\nStudy Data:\n")
print(data)

#Analysis
print("\nAverage Score:",np.mean(scores))
print("Total Study Hours:",np.sum(hours))
print("Most Efficient:",subjects[best])
print("Least Efficient:",subjects[worst])

#Goal Check

print("\nGoal Analysis (Target 75):")
for i in range(len(subjects)):
    if scores[i] >= 75:
        print(subjects[i],": Target Achieved ✅")
    elif scores[i] >= 50:
        print(subjects[i],": Needs Improvement ⚠️")
    else:
        print(subjects[i],": Failed ❌")
        
        
#plot hours and scores side by side 

#plt.subplot(1,2,1)
plt.bar(subjects,hours)
plt.title("Study Hours")
plt.xlabel("Subjects")
plt.ylabel("Hours")
 
#plt.subplot(1,2,2)
plt.plot(subjects,scores,marker='o')
plt.axhline(y=75,linestyle='--')  #target line
plt.title("Scores Vs Target")
plt.xlabel("Subjects")
plt.ylabel("Score")
 
plt.show()
 
#plot pie chart
#plt.subplot(2,2,1)
plt.pie(hours,labels=subjects,autopct="%1.1f%%")
plt.title("Study Time Share")
plt.show()