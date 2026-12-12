
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("reports/monthly_revenue.csv")

sns.set_theme(style="whitegrid")

plt.figure(figsize=(14, 7))

colors = sns.color_palette(
    "viridis",
    n_colors=len(df)
)

bars = plt.bar(
    df["sales_month"],
    df["monthly_revenue"],
    color=colors,
    edgecolor="black"
)

plt.title(
    "Monthly Retail Revenue Analysis",
    fontsize=18,
    fontweight="bold"
)

plt.xlabel("Month", fontsize=12)
plt.ylabel("Revenue", fontsize=12)

plt.xticks(rotation=45)

plt.bar_label(
    bars,
    fmt="%.0f",
    padding=3,
    fontsize=8
)

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig(
    "reports/monthly_revenue_chart.png",
    dpi=300
)

plt.show()

print("Monthly sales chart generated successfully!")
