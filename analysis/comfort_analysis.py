import pandas as pd
df = pd.read_csv("data/comfort_data.csv")


print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nBasic Statistics:")
print(df.describe())
