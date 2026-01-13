import pandas as pd
import requests

print("Running ETL job on EKS")

data = requests.get("https://jsonplaceholder.typicode.com/posts").json()
df = pd.DataFrame(data)

print(df.head())
print("ETL finished successfully")
