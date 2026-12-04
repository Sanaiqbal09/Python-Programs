import pandas as pd

data = pd.read_csv(r"C:\Users\LENOVO\OneDrive\Desktop\py\student_data.csv")

#df = data.sort_values(by="Course")
#df=data.groupby("Course")["Mark"].mean()
#df=data.groupby("Course")["Mark"].sum()
#df=data.groupby("Course")["Mark"].count()
df=data.groupby(["Course","Name"])["Mark"].sum()
print(df)