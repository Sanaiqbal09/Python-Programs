
'''
#1

import matplotlib.pyplot as plt
month = ["Jan","Feb","Mar","Apr","May","Jun"]
amount = [20,40,60,80,100,120]
plt.bar(month,amount,label="Sales")
plt.plot(month,amount,color="red",linestyle="--",label="Profit",marker="o")
plt.title("Monthly Sales and Profit Report")
plt.xlabel("Month")
plt.ylabel("Amount(in Thousands)")
plt.legend()
plt.show() 

'''
#2

