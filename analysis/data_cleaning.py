import pandas as pd

df = pd.read_csv("data/comfort_data.csv")

rating_cols = ["lighting", "crowd", "transport", "comfort"]

df[rating_cols] = df[rating_cols].astype(float)
for col in rating_cols:
    mean_value = df[col].mean()
    df.loc[(df[col] < 1) | (df[col] > 5), col] = round(mean_value, 1)

df.fillna(df.mean(numeric_only=True), inplace=True)

df["user_avg"] = df[rating_cols].mean(axis=1)

df.to_csv("data/comfort_data_cleaned.csv", index=False)

print("Data cleaning completed. Cleaned file saved as comfort_data_cleaned.csv")


