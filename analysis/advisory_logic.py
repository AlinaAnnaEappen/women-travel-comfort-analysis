import pandas as pd

df = pd.read_csv("data/location_comfort_index.csv")

def classify_comfort(score):
    if score >= 4.0:
        return "Comfortable"
    elif score >= 3.0:
        return "Moderately Comfortable"
    else:
        return "Use Caution"

df["advisory"] = df["comfort_index"].apply(classify_comfort)

df.to_csv("data/location_advisory.csv", index=False)

print("Advisory generated and saved as location_advisory.csv")
