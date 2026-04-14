import requests
import json
import time
from datetime import datetime,date

#In Function cat "fields" contains "title" data fetched from site. It's the input and helps me to categorize and return the category
def cat(fields):
  categories={
"technology":["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
"sports":["NFL","NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
"science":["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
"entertainment":["movie", "film", "music", "Netflix", "game", "book", "show","award", "streaming"],
"worldnews":["war","government", "country", "president", "election", "climate", "attack", "global"]
  }

  for key,value in categories.items():
    if any(word.lower() in fields.lower() for word in value):
      return key
    
#In the below code fetched the 500 id's from the url and saved it in "ids_data". Exception is handled. 
url1="https://hacker-news.firebaseio.com/v0/topstories.json"

headers = {"User-Agent": "TrendPulse/1.0"}
params={
    'limit':500
}
try:
	response=requests.get(url1,headers=headers,params=params)
	if response.status_code==200:
	  ids_data=response.json()

except Exception as e:
	print(f"Failed to fetch the ID's,Exception-{e} and Status Code is {response.status_code}")
 
 
#In the below code the goal is to fetch all id's story data requests and response to be saved in "all_stories" list. This list contains data for all ID's.
all_stories=[]

for id in ids_data:
  url2=f"https://hacker-news.firebaseio.com/v0/item/{id}.json"

  try:
    response=requests.get(url2,headers=headers,timeout=5)
    if response.status_code==200:
      stories=response.json()
      cat1=cat(stories.get("title")) #Function call and returns category value or Null(if no keyword matches)
      #The below are 7 fields as per question
      all_stories_serial={
    "post_id":stories.get("id"),
    "title":stories.get("title"),
    "category":cat1,
    "score":stories.get("score"),
    "num_comments":stories.get("descendants"),
    "author":stories.get("by"),
    "collected_at":datetime.now().strftime("%Y-%m-%d, %H:%M:%S")
    }
    all_stories.append(all_stories_serial)
    #print(all_stories_serial)

  except Exception as e:
    print(f"  [Error] ID {stories.get("id")}: {e}")
    continue #If any exception like id's data not found or page not found then it still continues
   
print(f"\nCount of All Stories:{len(all_stories)}")

#In the below code filteration of stories data such as 25 per category and Also eliminating null/None for category stories. Final data is stored in "all_stories_data" list.
all_stories_data=[]
dt=date.today().strftime("%Y%m%d") #To fetch current date value like 20260414. For filename purpose.
categories=["technology","worldnews","sports","science","entertainment"] 
cnt=0

for keys in categories:
  for i in range(len(all_stories)):
    if cnt<26:
      if all_stories[i]["category"]==keys:
        all_stories_data.append(all_stories[i])
        cnt+=1
  #print(cnt)
  cnt=0
  time.sleep(2) #Sleep time of 2 Seconds is given per category

path=f"C:\\Users\\Sushma Bhattu\\Desktop\\Mini_Project1\\data\\trends_{dt}"
print(f"\nCollected {len(all_stories_data)} stories. Saved to {path}.json")

#In the below code json file is created from "all_stories_data" list
with open(f"{path}.json","w") as file:
      json.dump(all_stories_data,file,indent=4)