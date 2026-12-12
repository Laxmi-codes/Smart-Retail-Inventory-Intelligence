
import pandas as pd
import matplotlib.pyplot as plt

# --------------------------------
# 1. LOAD INVENTORY DATA
# --------------------------------

df = pd.read_csv(
    "reports/inventory_replenishment_template.csv"
)

# --------------------------------
# 2. CHECK CURRENT STOCK
# --------------------------------

df = df.dropna(subset=["current_stock"]).copy()

# --------------------------------
# 3. CREATE INVENTORY STATUS
# --------------------------------

def check_stock(row):

    if row["current_stock"] <= row["reorder_point"] * 0.5:
        return "Critical"

    elif row["current_stock"] <= row["reorder_point"]:
        return "Warning"

    else:
        return "Healthy"


df["stock_status"] = df.apply(
    check_stock,
    axis=1
)

# --------------------------------
# 4. CALCULATE STOCK SHORTAGE
# --------------------------------

df["stock_shortage"] = (
    df["reorder_point"] - df["current_stock"]
).clip(lower=0)

# --------------------------------
# 5. DISPLAY INVENTORY ALERTS
# --------------------------------

print("\n--- INVENTORY ALERT REPORT ---")

print(
    df[
        [
            "store_nbr",
            "family",
            "current_stock",
            "reorder_point",
            "stock_status",
            "stock_shortage"
        ]
    ].to_string(index=False)
)

# --------------------------------
# 6. COUNT INVENTORY ALERTS
# --------------------------------

status_count = (
    df["stock_status"]
    .value_counts()
    .reindex(
        ["Critical", "Warning", "Healthy"],
        fill_value=0
    )
)

print("\n--- INVENTORY STATUS SUMMARY ---")
print(status_count)

# --------------------------------
# 7. SAVE ALERT REPORT
# --------------------------------

df.to_csv(
    "reports/inventory_alert_report.csv",
    index=False
)

print("\nInventory alert report saved!")

# --------------------------------
# 8. CREATE COLOURFUL CHART
# --------------------------------

colors = [
    "#FF4D4D",
    "#FFB84D",
    "#4CAF50"
]

plt.figure(figsize=(10, 6))

bars = plt.bar(
    status_count.index,
    status_count.values,
    color=colors,
    edgecolor="black",
    linewidth=1
)

for bar in bars:

    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height,
        str(int(height)),
        ha="center",
        va="bottom",
        fontsize=12,
        fontweight="bold"
    )

plt.title(
    "Retail Inventory Risk Dashboard",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Inventory Status")
plt.ylabel("Number of Store-Category Records")

plt.grid(
    axis="y",
    linestyle="--",
    alpha=0.4
)

plt.tight_layout()

plt.savefig(
    "reports/inventory_risk_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nINVENTORY ALERT SYSTEM COMPLETED!")
