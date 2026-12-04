'''

import pandas as pd
data=pd.DataFrame({
    "Student":["Sana","Niya","Shifna"],
    "Course":["Python","Django","Python"]
})
data["Course"]=data["Course"].replace({
    "Python":"Python Full Stack",
    "Django":"Django REST"})
print(data)
'''

import pandas as pd
dat=pd.DataFrame({"Mark":[50,60,70]})
dat["Mark"]=dat["Mark"].astype(float)
print(dat)