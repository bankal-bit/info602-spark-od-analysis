import matplotlib.pyplot as plt
import pandas as pd

# Chart 1: OD Rate Trend by Year
df1 = pd.read_csv("output_yearly_trend.csv")
plt.figure(figsize=(10, 6))
plt.plot(df1["year"], df1["avg_rate"], marker="o", color="steelblue", linewidth=2)
plt.title("Drug Overdose ED Visit Rate by Year (Virginia)", fontsize=14)
plt.xlabel("Year")
plt.ylabel("Avg Rate per 10,000 Visits")
plt.xticks(df1["year"])
plt.grid(True)
plt.tight_layout()
plt.savefig("chart_yearly_trend.png")
print("Saved chart_yearly_trend.png")

# Chart 2: Avg Rate by Drug Type
df2 = pd.read_csv("output_drug_type.csv")
plt.figure(figsize=(8, 5))
plt.bar(df2["drug_type"], df2["avg_rate"], color=["steelblue","orange","green","red"])
plt.title("Avg OD ED Visit Rate by Drug Type", fontsize=14)
plt.xlabel("Drug Type")
plt.ylabel("Avg Rate per 10,000 Visits")
plt.tight_layout()
plt.savefig("chart_drug_type.png")
print("Saved chart_drug_type.png")

# Chart 3: Top 10 Localities
df3 = pd.read_csv("output_top10.csv")
plt.figure(figsize=(10, 6))
plt.barh(df3["locality"][::-1], df3["avg_rate"][::-1], color="tomato")
plt.title("Top 10 Localities by Avg OD ED Visit Rate", fontsize=14)
plt.xlabel("Avg Rate per 10,000 Visits")
plt.tight_layout()
plt.savefig("chart_top10.png")
print("Saved chart_top10.png")

# Chart 4: Drug Type Trend by Year
df4 = pd.read_csv("output_drugtype_by_year.csv")
plt.figure(figsize=(10, 6))
for drug in df4["drug_type"].unique():
    subset = df4[df4["drug_type"] == drug]
    plt.plot(subset["year"], subset["avg_rate"], marker="o", label=drug, linewidth=2)
plt.title("OD Rate by Drug Type Over Time", fontsize=14)
plt.xlabel("Year")
plt.ylabel("Avg Rate per 10,000 Visits")
plt.legend()
plt.xticks(df4["year"].unique())
plt.grid(True)
plt.tight_layout()
plt.savefig("chart_drugtype_by_year.png")
print("Saved chart_drugtype_by_year.png")

print("\n=== ALL CHARTS SAVED ===")
