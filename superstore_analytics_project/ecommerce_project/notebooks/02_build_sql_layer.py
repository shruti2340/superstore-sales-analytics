"""
02_build_sql_layer.py
Loads cleaned data into SQLite and runs business-question SQL queries.
"""
import sqlite3
import pandas as pd

df = pd.read_csv('../data/cleaned_superstore.csv', parse_dates=['order_date', 'ship_date'])

conn = sqlite3.connect('../sql/superstore.db')
df.to_sql('orders', conn, if_exists='replace', index=False)
print("Loaded", len(df), "rows into sql/superstore.db (table: orders)")

queries = {
"1_monthly_revenue_trend": """
    SELECT order_year, order_month, order_month_name,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(SUM(profit), 2) AS total_profit
    FROM orders
    GROUP BY order_year, order_month
    ORDER BY order_year, order_month;
""",

"2_top_10_products_by_sales": """
    SELECT product_name, product_category,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(SUM(profit), 2) AS total_profit,
           SUM(order_quantity) AS units_sold
    FROM orders
    GROUP BY product_name
    ORDER BY total_sales DESC
    LIMIT 10;
""",

"3_profitability_by_category": """
    SELECT product_category,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(SUM(profit), 2) AS total_profit,
           ROUND(SUM(profit) * 100.0 / SUM(sales), 2) AS profit_margin_pct,
           COUNT(DISTINCT order_id) AS num_orders
    FROM orders
    GROUP BY product_category
    ORDER BY total_profit DESC;
""",

"4_customer_segment_performance": """
    SELECT customer_segment,
           COUNT(DISTINCT customer_name) AS num_customers,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(AVG(sales), 2) AS avg_order_value,
           ROUND(SUM(profit), 2) AS total_profit
    FROM orders
    GROUP BY customer_segment
    ORDER BY total_sales DESC;
""",

"5_regional_performance": """
    SELECT region, province,
           ROUND(SUM(sales), 2) AS total_sales,
           ROUND(SUM(profit), 2) AS total_profit,
           COUNT(DISTINCT order_id) AS num_orders
    FROM orders
    GROUP BY region, province
    ORDER BY total_sales DESC
    LIMIT 15;
""",

"6_loss_making_orders_analysis": """
    SELECT product_category, ship_mode,
           COUNT(*) AS num_loss_orders,
           ROUND(SUM(profit), 2) AS total_loss,
           ROUND(AVG(discount), 3) AS avg_discount
    FROM orders
    WHERE is_loss_making = 1
    GROUP BY product_category, ship_mode
    ORDER BY total_loss ASC
    LIMIT 10;
""",

"7_shipping_mode_efficiency": """
    SELECT ship_mode,
           ROUND(AVG(shipping_delay_days), 2) AS avg_delay_days,
           ROUND(AVG(shipping_cost), 2) AS avg_shipping_cost,
           COUNT(*) AS num_orders
    FROM orders
    GROUP BY ship_mode
    ORDER BY avg_delay_days;
""",

"8_top_customers_by_value": """
    SELECT customer_name, customer_segment,
           COUNT(DISTINCT order_id) AS num_orders,
           ROUND(SUM(sales), 2) AS lifetime_sales,
           ROUND(SUM(profit), 2) AS lifetime_profit
    FROM orders
    GROUP BY customer_name
    ORDER BY lifetime_sales DESC
    LIMIT 10;
""",

"9_discount_impact_on_profit": """
    SELECT
        CASE
            WHEN discount = 0 THEN 'No Discount'
            WHEN discount <= 0.05 THEN 'Low (0-5%)'
            WHEN discount <= 0.10 THEN 'Medium (5-10%)'
            ELSE 'High (>10%)'
        END AS discount_band,
        COUNT(*) AS num_orders,
        ROUND(AVG(profit_margin_pct), 2) AS avg_profit_margin_pct,
        ROUND(SUM(profit), 2) AS total_profit
    FROM orders
    GROUP BY discount_band
    ORDER BY avg_profit_margin_pct DESC;
"""
}

# Run each query, save result as CSV, and print a preview
import os
os.makedirs('../reports/query_results', exist_ok=True)

for name, sql in queries.items():
    result = pd.read_sql_query(sql, conn)
    result.to_csv(f'../reports/query_results/{name}.csv', index=False)
    print(f"\n=== {name} ===")
    print(result.head(5).to_string(index=False))

conn.close()
print("\n\nAll queries executed. Results saved to reports/query_results/")
print("SQLite DB saved to sql/superstore.db")
