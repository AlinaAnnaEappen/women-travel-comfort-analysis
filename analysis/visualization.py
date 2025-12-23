import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/location_advisory.csv")


plt.figure(figsize=(8,5))
df.groupby("location")["comfort_index"].mean().plot(
    kind="bar", color="#4CAF50"
)
plt.title("Average Comfort Index by Location", fontsize=14)
plt.xlabel("Location", fontsize=12)
plt.ylabel("Comfort Index", fontsize=12)
plt.xticks(rotation=45)
plt.ylim(0,5)
plt.tight_layout()
plt.savefig("data/avg_comfort_by_location.png")
plt.show()


plt.figure(figsize=(6,5))
df.groupby("time_of_visit")["comfort_index"].mean().plot(
    kind="bar", color="#2196F3"
)
plt.title("Day vs Night Comfort Comparison", fontsize=14)
plt.xlabel("Time of Visit", fontsize=12)
plt.ylabel("Comfort Index", fontsize=12)
plt.xticks(rotation=0)
plt.ylim(0,5)
plt.tight_layout()
plt.savefig("data/day_night_comfort.png")
plt.show()


plt.figure(figsize=(6,6))
df["advisory"].value_counts().plot(
    kind="pie", autopct="%1.1f%%", colors=["#4CAF50","#FFC107","#F44336"]
)
plt.title("Comfort Advisory Distribution", fontsize=14)
plt.ylabel("")
plt.tight_layout()
plt.savefig("data/advisory_distribution.png")
plt.show()
