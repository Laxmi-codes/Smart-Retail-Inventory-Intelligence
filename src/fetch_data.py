
import pandas as pd
from mysql_connection import create_connection

connection = create_connection()

if connection:
    query = """
    SELECT
        store_nbr,
        ROUND(SUM(sales), 2) AS total_revenue
    FROM sales
    GROUP BY store_nbr
    ORDER BY total_revenue DESC
    LIMIT 10;
    """

    df = pd.read_sql(query, connection)

    print("\nTOP 10 STORES")
    print(df.to_string(index=False))
    df.to_csv("reports/top_10_stores.csv",index=False)
    print("Report saved successfully!")

    connection.close()
