import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

path=f"C:\\Users\\Sushma Bhattu\\Desktop\\Mini_Project1\\data\\"
df=pd.read_csv(f"{path}\\trends_20260414.csv")
df1=df

#We suspect long titles might affect engagement. We focus on the numeric relationship between score, comments, and title length.
df1["title_length"]=df1["title"].apply(len)
numeric_cols=df1[["score","num_comments","title_length"]]
corr_hm=numeric_cols.corr()
plt.figure(figsize=(12,6))
sns.heatmap(corr_hm,annot=True,cmap="coolwarm")
plt.title("Correlation: Score vs. Comments vs. Title Length")
plt.show()
print(f"\n\n")


plt.figure(figsize=(12,6))
#To understand the relationship and if any outliers between them
sns.scatterplot(data=df1,x="score",y="num_comments",hue="category",alpha=0.7)
plt.xlabel("Number of upvotes")
plt.ylabel("Number of comments")
plt.title("Score Vs Comments")
plt.grid(True,alpha=0.3)
plt.show()
print("\n\n")


plt.figure(figsize=(12,6))
#To understand the distribution of "Scores"
sns.histplot(df1['score'],bins=15,color="purple",edgecolor="black",kde=True)
plt.xlabel("Number of upvotes (Scores)")
plt.ylabel("Frequency")
plt.title("Distribution of Scores")
plt.show()
