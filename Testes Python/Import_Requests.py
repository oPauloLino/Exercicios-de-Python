import requests
import pandas as pd
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
df = pd.DataFrame(response.json())
print(df.head())