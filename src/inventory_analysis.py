
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# -----------------------------------
# 1. LOAD DATA
# -----------------------------------

df = pd.read_csv("data/raw/train.csv")

df["date"] = pd.to_datetime(df["date"])

print("\nDATA LOADED SUCCESSFULLY")

# -----------------------------------
# 2. SET BUSINESS ASSUMPTIONS
# -----------------------------------

lead_time_days = 7
service_factor = 1.65
analysis_days = 28

# -----------------------------------
# 3. FIND RECENT 28 DAYS
# -----------------------------------

latest_date = df["date"].max()

start_date = latest_date - pd.Timedelta(
    days=analysis_days - 1
)

recent_data = df[
    (df["date"] >= start_date) &
    (df["date"] <= latest_date)
].copy()

print("\nAnalysis period:")
print(start_date.date(), "to", latest_date.date())

# -----------------------------------
# 4. CALCULATE DAILY SALES
# -----------------------------------

daily_demand = recent_data.groupby(
    ["store_nbr", "family", "date"]
)["sales"].sum().reset_index()

# -----------------------------------
# 5. CALCULATE DEMAND METRICS
# -----------------------------------

inventory = daily_demand.groupby(
    ["store_nbr", "family"]
)["sales"].agg(
    average_daily_sales="mean",
    daily_sales_std="std",
    total_sales="sum",
    observed_days="count"
).reset_index()

inventory["daily_sales_std"] = (
    inventory["daily_sales_std"].fillna(0)
)

# -----------------------------------
# 6. CALCULATE SAFETY STOCK
# -----------------------------------

inventory["safety_stock"] = (
    service_factor *
    inventory["daily_sales_std"] *
    np.sqrt(lead_time_days)
)

# -----------------------------------
# 7. CALCULATE REORDER POINT
# -----------------------------------

inventory["lead_time_demand"] = (
    inventory["average_daily_sales"] *
    lead_time_days
)

inventory["reorder_point"] = (
    inventory["lead_time_demand"] +
    inventory["safety_stock"]
)

# Round inventory values
columns_to_round = [
    "average_daily_sales",
    "daily_sales_std",
    "safety_stock",
    "lead_time_demand",
    "reorder_point"
]

inventory[columns_to_round] = (
    inventory[columns_to_round].round(2)
)

# -----------------------------------
# 8. CREATE CURRENT STOCK TEMPLATE
# -----------------------------------

inventory["current_stock"] = np.nan

inventory["replenishment_status"] = (
    "Pending Stock Entry"
)

# -----------------------------------
# 9. SAVE INVENTORY REPORT
# -----------------------------------

Path("reports").mkdir(exist_ok=True)

inventory.to_csv(
    "reports/inventory_replenishment_template.csv",
    index=False
)

print("\nINVENTORY REPORT SAVED SUCCESSFULLY")

# -----------------------------------
# 10. DISPLAY TOP 10 INVENTORY
#     REQUIREMENTS
# -----------------------------------

top_inventory = inventory.sort_values(
    "reorder_point",
    ascending=False
).head(10).copy()

top_inventory["store_category"] = (
    "Store " +
    top_inventory["store_nbr"].astype(str) +
    " - " +
    top_inventory["family"]
)

print("\n--- TOP 10 REORDER REQUIREMENTS ---")

print(
    top_inventory[
        [
            "store_category",
            "average_daily_sales",
            "safety_stock",
            "reorder_point"
        ]
    ].to_string(index=False)
)

# -----------------------------------
# 11. CREATE COLOURFUL CHART
# -----------------------------------

colors = [
    "#FF6B6B",
    "#FFA94D",
    "#FFD43B",
    "#69DB7C",
    "#38D9A9",
    "#4DABF7",
    "#9775FA",
    "#F06595",
    "#20C997",
    "#845EF7"
]

chart_data = top_inventory.sort_values(
    "reorder_point"
)

plt.figure(figsize=(13, 7))

bars = plt.barh(
    chart_data["store_category"],
    chart_data["reorder_point"],
    color=colors,
    edgecolor="black"
)

# Add data labels
for bar in bars:

    width = bar.get_width()

    plt.text(
        width,
        bar.get_y() + bar.get_height() / 2,
        f" {width:,.0f}",
        va="center",
        fontsize=9,
        fontweight="bold"
    )

plt.title(
    "Top 10 Store-Category Reorder Points",
    fontsize=16,
    fontweight="bold"
)

plt.xlabel("Estimated Reorder Point (Units)")
plt.ylabel("Store and Product Category")

plt.grid(
    axis="x",
    linestyle="--",
    alpha=0.4
)

plt.tight_layout()

plt.savefig(
    "reports/inventory_reorder_analysis.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("\nINVENTORY ANALYSIS COMPLETED!")
