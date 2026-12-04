
#lineplot
'''
import seaborn as sns
import matplotlib.pyplot as plt
sns.set_theme()
X = [1,2,3,4,5]
Y = [5,10,15,20,25]
sns.lineplot(x=X,y=Y)
plt.title("Seaborn Graph")
plt.show()
'''

#Scatter plot
'''
import seaborn as sns
import matplotlib.pyplot as plt
tips=sns.load_dataset("tips")
sns.scatterplot(x="total_bill",y="tip",data=tips)
plt.show()
'''

#bar plot
'''
import seaborn as sns
import matplotlib.pyplot as plt
tips=sns.load_dataset("tips")
sns.barplot(x="day",y="total_bill",data=tips)
plt.show()
'''

#Histogram
'''
import seaborn as sns
import matplotlib.pyplot as plt
tips=sns.load_dataset("tips")
sns.histplot(tips["total_bill"])
plt.show()
'''

#Box plot
'''
import seaborn as sns
import matplotlib.pyplot as plt
tips=sns.load_dataset("tips")
sns.boxplot(x="day",y="total_bill",data=tips)
plt.show()

'''

#count plot
'''
import seaborn as sns
import matplotlib.pyplot as plt
tips=sns.load_dataset("tips")
sns.countplot(x="day",data=tips)
plt.show()
'''

#violin plot
'''
import seaborn as sns
import matplotlib.pyplot as plt
tips=sns.load_dataset("tips")
sns.violinplot(x="day",y="total_bill",data=tips)
plt.show()
'''

#pair plot
'''
import seaborn as sns
import matplotlib.pyplot as plt
iris=sns.load_dataset("iris")
sns.pairplot(iris)
plt.show()
'''

#heatmap
'''
import seaborn as sns
import matplotlib.pyplot as plt
iris=sns.load_dataset("iris")
corr=iris.corr(numeric_only=True)
sns.heatmap(corr,annot=True)
plt.show()
'''

#KDE plot
import seaborn as sns
import matplotlib.pyplot as plt
tips=sns.load_dataset("tips")
sns.kdeplot(tips["total_bill"],fill=True)
plt.show()