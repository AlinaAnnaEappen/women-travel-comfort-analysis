import pandas as pd

df = pd.read_csv("data/comfort_data_cleaned.csv")

rating_cols = ["lighting", "crowd", "transport", "comfort"]

df["comfort_index"] = df[rating_cols].mean(axis=1).round(2)

location_summary = (
    df.groupby(["location", "time_of_visit"])["comfort_index"]
    .mean()
    .reset_index()
)

location_summary["comfort_index"] = location_summary["comfort_index"].round(2)

location_summary.to_csv(
    "data/location_comfort_index.csv", index=False
)

print("Comfort Index calculated and saved as location_comfort_index.csv")
