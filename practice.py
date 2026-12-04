
import pandas as pd
data=pd.DataFrame({
    "Student":["Sana","Niya","Sana","Shifna"],
    "Mark":[80,75,80,90]

})

fd=data.duplicated()
print(fd)
dp=data.drop_duplicates()
print(dp)

dp["New_mark"]=dp["Mark"].apply(lambda y:y+5)
print(dp)