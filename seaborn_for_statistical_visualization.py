import seaborn as sns 
import pandas as pd
import matplotlib.pyplot as plt 
# Sample dataset 
data = {"Age": [22, 25, 30, 35, 40, 45, 50]} 
df = pd.DataFrame(data)
sns.histplot(df["Age"], bins=5, kde=True) 
plt.show()