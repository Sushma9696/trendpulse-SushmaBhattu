import pandas as pd

path=f"C:\\Users\\Sushma Bhattu\\Desktop\\Mini_Project1\\data\\"
df1=pd.read_csv(f"{path}\\trends_20260414.csv") #Reading csv file into a dataframe
df1.info() #datatypes and type of datatype checks
print(f"\n{df1.head()}") #To understand data
print(f"\n{df1.describe()}") #To understand statistical metrics
print(f"\n{df1.isnull().sum()}") #To check on null values 
print(f"\n{df1.duplicated().sum()}") #To check on duplicated values 