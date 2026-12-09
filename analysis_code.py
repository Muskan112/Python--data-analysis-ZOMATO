#STEP 1: IMPORTING LIBRARIES
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

#STEP 2: CREATE A DATAFRAME
df = pd.read_csv("Zomato data .csv")
print(df)

#CONVERT THE DATA TYPE OF COLUMN RATE
def handlerate(value):
  value = str(value).split('/')
  value = value[0]
  return float(value)
df['rate'] = df['rate'].apply(handlerate)
print(df.head())

# FIND MAJORITY OF THE RESTAURANT FALLS IN DINING CATEGORY
sns.countplot(x=df['listed_in(type)'])
plt.xlabel("type of restaurant")

# FIND WHICH RESTRAURANTS HAVE THE MOST NUMBER OF VOTES
grouped_data = df.groupby('listed_in(type)')['votes'].sum()
result = pd.DataFrame({"Votes": grouped_data})
print(result)
plt.plot(result, c="green", marker= "o")
plt.xlabel("Type of restaurant", c="red", size= 20)
plt.ylabel("Votes", c="red", size=20)
plt.show()

#FIND THE RATINGS THAT THE MAJORITY OF RESTAURANTS HAVE RECEIVED
plt.hist(df['rate'], bins=5)
plt.title("Distribution of Ratings")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.show()

#FIND THE COUPLE'S AVERAGE SPENDING ON EACH ORDER ONLINE
couple_data = df['approx_cost(for two people)']
sns.countplot(x=couple_data)

# WHICH MODE HAS RECEIVED THE MAXIMUM RATING
plt.figure(figsize=(6,6))
sns.boxplot(x='online_order', y='rate', data=df)
plt.title("Online Order vs Rating")
plt.show()

#WHICH TYPE OF RESTAURANT RECEIVED MORE OFFLINE ORDERS
pivot_table= df.pivot_table(index='listed_in(type)', columns='online_order', fill_value = 0, aggfunc='size')
sns.heatmap(pivot_table, annot= True, cmap= 'YlGnBu', fmt= 'd')
plt.title("HeatMap")
plt.xlabel("Online Order")
plt.ylabel("Type of Restaurant")
plt.show()
