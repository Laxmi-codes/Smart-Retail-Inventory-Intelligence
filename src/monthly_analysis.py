
import pandas as pd
from mysql_connection import create_connection

connection = create_connection()

if connection:
    query = """
    SELECT
        DATE_FORMAT(date, '%Y-%m') AS sales_month,
        ROUND(SUM(sales), 2) AS monthly_revenue
    FROM sales
    GROUP BY DATE_FORMAT(date, '%Y-%m')
    ORDER BY sales_month;
    """

    df = pd.read_sql(query, connection)

    print("\nMONTHLY REVENUE ANALYSIS")
    print(df.to_string(index=False))

    df.to_csv("reports/monthly_revenue.csv", index=False)

    print("\nMonthly report saved successfully!")

    connection.close()
