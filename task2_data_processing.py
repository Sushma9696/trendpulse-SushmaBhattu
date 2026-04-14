import json
import pandas as pd

path=f"C:\\Users\\Sushma Bhattu\\Desktop\\Mini_Project1\\data\\"
file_name=f"{path}\\trends_20260414.json"

#Reading json file
with open(file_name,"r") as file:
  data1_stories=json.load(file)

#My idea was to convert json to df and to csv file to ease the process
df=pd.DataFrame(data1_stories)
df.to_csv(f"{path}\\trends_20260414.csv",index=False)