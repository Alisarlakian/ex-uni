import requests
import pandas as pd 
import sys
import os

folder = "mydata"
os.makedirs(folder, exist_ok=True)

URL="https://jsonplaceholder.typicode.com/users"
response=requests.get(URL)
if response.status_code!=200:
  print('The request was unsuccessful.',response.status_code)
  sys.exit() 

data=response.json()
df=pd.DataFrame(data) 

df.to_csv(os.path.join(folder, 'users.csv'))
df.to_excel(os.path.join(folder, 'users.xlsx'))
df.to_json(os.path.join(folder, 'users.json'))
df.to_html(os.path.join(folder, 'users.html'))

print(" number of members :", len(df))
print(" Sample data  :")
print(df.head())
