
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from mysql_connection import create_connection

# Create reports folder if needed
Path("reports").mkdir(exist_ok=True)

# Connect to MySQL
connection = create_connection()

if connection:

    try:
        # 1. Category performance
        category_query = """
        SELECT
            family,
            ROUND(SUM(sales), 2) AS total_revenue
        FROM sales
        GROUP BY family
        ORDER BY total_revenue DESC
        LIMIT 10;
        """

        category_df = pd.read_sql(category_query, connection)

        # 2. Store performance
        store_query = """
        SELECT
            store_nbr,
            ROUND(SUM(sales), 2) AS total_revenue
        FROM sales
        GROUP BY store_nbr
        ORDER BY total_revenue DESC
        LIMIT 10;
        """

        store_df = pd.read_sql(store_query, connection)

        # 3. Promotion analysis
        promotion_query = """
        SELECT
            CASE
                WHEN onpromotion > 0 THEN 'Promotion'
                ELSE 'No Promotion'
            END AS promotion_status,
            ROUND(SUM(sales), 2) AS total_revenue
        FROM sales
        GROUP BY promotion_status;
        """

        promotion_df = pd.read_sql(promotion_query, connection)

        # 4. Weekday analysis
        weekday_query = """
        SELECT
            DAYNAME(date) AS weekday,
            DAYOFWEEK(date) AS weekday_number,
            ROUND(SUM(sales), 2) AS total_revenue
        FROM sales
        GROUP BY weekday, weekday_number
        ORDER BY weekday_number;
        """

        weekday_df = pd.read_sql(weekday_query, connection)

        print("\nAll four datasets fetched successfully!")

    finally:
        connection.close()

    # Save datasets
    category_df.to_csv("reports/category_performance.csv", index=False)
    store_df.to_csv("reports/store_performance.csv", index=False)
    promotion_df.to_csv("reports/promotion_performance.csv", index=False)
    weekday_df.to_csv("reports/weekday_performance.csv", index=False)

    # Prepare visualisation
    sns.set_theme(style="whitegrid")

    fig, axes = plt.subplots(2, 2, figsize=(18, 12))

    fig.suptitle(
        "SMART RETAIL - ADVANCED BUSINESS ANALYTICS",
        fontsize=21,
        fontweight="bold"
    )

    # Chart 1: Category performance
    category_colors = sns.color_palette(
        "viridis", len(category_df)
    )

    bars1 = axes[0, 0].barh(
        category_df["family"],
        category_df["total_revenue"],
        color=category_colors
    )

    axes[0, 0].invert_yaxis()
    axes[0, 0].set_title("Top 10 Product Categories", fontweight="bold")
    axes[0, 0].set_xlabel("Revenue")

    axes[0, 0].bar_label(
        bars1,
        fmt="%.0f",
        padding=3,
        fontsize=8
    )

    # Chart 2: Store performance
    store_colors = sns.color_palette(
        "magma", len(store_df)
    )

    bars2 = axes[0, 1].bar(
        store_df["store_nbr"].astype(str),
        store_df["total_revenue"],
        color=store_colors,
        edgecolor="black"
    )

    axes[0, 1].set_title("Top 10 Stores by Revenue", fontweight="bold")
    axes[0, 1].set_xlabel("Store Number")
    axes[0, 1].set_ylabel("Revenue")

    axes[0, 1].bar_label(
        bars2,
        fmt="%.0f",
        padding=3,
        fontsize=8,
        rotation=45
    )

    # Chart 3: Promotion analysis
    promotion_colors = ["#E76F51", "#2A9D8F"]

    bars3 = axes[1, 0].bar(
        promotion_df["promotion_status"],
        promotion_df["total_revenue"],
        color=promotion_colors,
        edgecolor="black"
    )

    axes[1, 0].set_title("Promotion vs No Promotion", fontweight="bold")
    axes[1, 0].set_ylabel("Revenue")

    axes[1, 0].bar_label(
        bars3,
        fmt="%.0f",
        padding=4
    )

    # Chart 4: Weekday analysis
    weekday_colors = sns.color_palette(
        "coolwarm", len(weekday_df)
    )

    bars4 = axes[1, 1].bar(
        weekday_df["weekday"],
        weekday_df["total_revenue"],
        color=weekday_colors,
        edgecolor="black"
    )

    axes[1, 1].set_title("Sales by Weekday", fontweight="bold")
    axes[1, 1].set_xlabel("Weekday")
    axes[1, 1].set_ylabel("Revenue")
    axes[1, 1].tick_params(axis="x", rotation=30)

    axes[1, 1].bar_label(
        bars4,
        fmt="%.0f",
        padding=3,
        fontsize=8
    )

    # Final formatting
    for ax in axes.flat:
        ax.grid(axis="y", linestyle="--", alpha=0.4)
        ax.set_axisbelow(True)

    plt.tight_layout(rect=[0, 0, 1, 0.95])

    plt.savefig(
        "reports/advanced_retail_dashboard.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

    print("\nAdvanced retail dashboard generated!")
    print("Check your reports folder.")
