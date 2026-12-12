
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Load dataset
df = pd.read_csv("data/raw/train.csv")

# Create promotion status
df["promotion_status"] = df["onpromotion"].apply(
    lambda x: "On Promotion" if x > 0 else "No Promotion"
)

# Calculate average sales by category and promotion status
category_promotion = df.groupby(
    ["family", "promotion_status"]
)["sales"].mean().unstack()

# Select top 10 categories by overall average sales
top_categories = (
    df.groupby("family")["sales"]
    .mean()
    .nlargest(10)
    .index
)

category_promotion = category_promotion.loc[top_categories]

# Display results
print("\n--- CATEGORY PROMOTION ANALYSIS ---")
print(category_promotion.round(2))

# Create colourful grouped bar chart
categories = category_promotion.index
x = np.arange(len(categories))
width = 0.35

fig, ax = plt.subplots(figsize=(14, 7))

bar1 = ax.bar(
    x - width / 2,
    category_promotion["No Promotion"],
    width,
    label="No Promotion",
    color="#4DABF7",
    edgecolor="black"
)

bar2 = ax.bar(
    x + width / 2,
    category_promotion["On Promotion"],
    width,
    label="On Promotion",
    color="#FF922B",
    edgecolor="black"
)

# Chart formatting
ax.set_title(
    "Average Sales by Category: Promotion Comparison",
    fontsize=15,
    fontweight="bold"
)

ax.set_xlabel("Product Category", fontsize=12)
ax.set_ylabel("Average Units Sold per Record", fontsize=12)

ax.set_xticks(x)
ax.set_xticklabels(categories, rotation=40, ha="right")

ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

# Save chart
plt.savefig(
    "reports/category_promotion_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

