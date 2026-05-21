import sqlite3
import pandas as pd
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\processed\\insightflow_clean.csv')

conn = sqlite3.connect('C:\\Users\\win 10\\Desktop\\InsightFlow\\sql\\insightflow.db')
df.to_sql('orders', conn, if_exists='replace', index=False)

print("=" * 70)
print("INSIGHTFLOW - SQL BUSINESS ANALYSIS")
print("Analyst-Level Business Intelligence Queries")
print("=" * 70)

queries = [
    ("Q1: Total Revenue & Key Metrics", """
        SELECT 
            COUNT(DISTINCT order_id) AS total_orders,
            COUNT(DISTINCT customer_id) AS total_customers,
            ROUND(SUM(final_price), 2) AS total_revenue,
            ROUND(AVG(final_price), 2) AS avg_order_value,
            ROUND(SUM(final_price) / COUNT(DISTINCT customer_id), 2) AS revenue_per_customer
        FROM orders;
    """),
    ("Q2: Top 10 Customers by Revenue", """
        SELECT 
            customer_id,
            region,
            loyalty_tier,
            ROUND(SUM(final_price), 2) AS total_spent,
            COUNT(order_id) AS order_count,
            ROUND(AVG(final_price), 2) AS avg_order_value
        FROM orders
        GROUP BY customer_id
        ORDER BY total_spent DESC
        LIMIT 10;
    """),
    ("Q3: Revenue by Product Category", """
        SELECT 
            product_category,
            ROUND(SUM(final_price), 2) AS total_revenue,
            COUNT(order_id) AS order_count,
            ROUND(AVG(final_price), 2) AS avg_price,
            ROUND(SUM(quantity), 0) AS total_units_sold
        FROM orders
        GROUP BY product_category
        ORDER BY total_revenue DESC;
    """),
    ("Q4: Monthly Revenue Trend", """
        SELECT 
            year_month,
            ROUND(SUM(final_price), 2) AS monthly_revenue,
            COUNT(order_id) AS order_count,
            ROUND(AVG(final_price), 2) AS avg_order_value
        FROM orders
        GROUP BY year_month
        ORDER BY year_month;
    """),
    ("Q5: Revenue & Performance by Region", """
        SELECT 
            region,
            COUNT(DISTINCT customer_id) AS customer_count,
            ROUND(SUM(final_price), 2) AS total_revenue,
            ROUND(AVG(final_price), 2) AS avg_order_value,
            ROUND(SUM(final_price) / COUNT(DISTINCT customer_id), 2) AS revenue_per_customer
        FROM orders
        GROUP BY region
        ORDER BY total_revenue DESC;
    """),
    ("Q6: High Churn Risk Customers", """
        SELECT 
            customer_id,
            loyalty_tier,
            engagement_score,
            discount_dependency_score,
            churn_risk_category,
            ROUND(predicted_churn_probability, 4) AS churn_probability,
            ROUND(total_revenue, 2) AS total_revenue,
            total_orders,
            recency_days
        FROM orders
        WHERE churn_risk_category = 'High Risk'
        GROUP BY customer_id
        ORDER BY predicted_churn_probability DESC
        LIMIT 15;
    """),
    ("Q7: Repeat Purchase Customers", """
        SELECT 
            customer_id,
            total_orders,
            ROUND(total_revenue, 2) AS total_revenue,
            ROUND(purchase_frequency, 2) AS purchase_frequency,
            loyalty_tier,
            CASE 
                WHEN total_orders >= 5 THEN 'Very Loyal'
                WHEN total_orders >= 3 THEN 'Loyal'
                ELSE 'Occasional'
            END AS loyalty_segment
        FROM orders
        GROUP BY customer_id
        HAVING total_orders >= 3
        ORDER BY total_orders DESC
        LIMIT 15;
    """),
    ("Q8: Customer Segmentation Analysis", """
        SELECT 
            churn_risk_category,
            COUNT(DISTINCT customer_id) AS customer_count,
            ROUND(AVG(total_revenue), 2) AS avg_revenue,
            ROUND(AVG(clv), 2) AS avg_clv,
            ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction,
            ROUND(AVG(predicted_churn_probability), 4) AS avg_churn_probability
        FROM orders
        GROUP BY churn_risk_category
        ORDER BY avg_revenue DESC;
    """),
    ("Q9: Discount Dependency Impact", """
        SELECT 
            discount_dependency_score,
            COUNT(DISTINCT customer_id) AS customer_count,
            ROUND(AVG(total_revenue), 2) AS avg_revenue,
            ROUND(AVG(clv), 2) AS avg_clv,
            ROUND(AVG(predicted_churn_probability), 4) AS avg_churn_prob
        FROM orders
        GROUP BY discount_dependency_score
        ORDER BY avg_revenue DESC;
    """),
    ("Q10: Payment Method Analysis", """
        SELECT 
            payment_method,
            COUNT(order_id) AS transaction_count,
            ROUND(SUM(final_price), 2) AS total_revenue,
            ROUND(AVG(final_price), 2) AS avg_transaction_value,
            ROUND(100.0 * COUNT(order_id) / (SELECT COUNT(*) FROM orders), 2) AS transaction_pct
        FROM orders
        GROUP BY payment_method
        ORDER BY total_revenue DESC;
    """),
    ("Q11: Quarterly Performance", """
        SELECT 
            year,
            quarter,
            ROUND(SUM(final_price), 2) AS quarterly_revenue,
            COUNT(DISTINCT customer_id) AS active_customers,
            COUNT(order_id) AS total_orders,
            ROUND(AVG(final_price), 2) AS avg_order_value
        FROM orders
        GROUP BY year, quarter
        ORDER BY year, quarter;
    """),
    ("Q12: Loyalty Tier Performance Summary", """
        SELECT 
            loyalty_tier,
            COUNT(DISTINCT customer_id) AS customer_count,
            ROUND(AVG(total_revenue), 2) AS avg_revenue,
            ROUND(AVG(clv), 2) AS avg_clv,
            ROUND(AVG(satisfaction_score), 2) AS avg_satisfaction,
            ROUND(AVG(predicted_churn_probability), 4) AS avg_churn_prob
        FROM orders
        GROUP BY loyalty_tier
        ORDER BY avg_revenue DESC;
    """),
]

for title, query in queries:
    print(f"\n{'-' * 70}")
    print(f"{title}")
    print(f"{'-' * 70}")
    try:
        result = pd.read_sql_query(query, conn)
        print(result.to_string(index=False))
    except Exception as e:
        print(f"Error: {e}")

conn.close()
print(f"\n{'=' * 70}")
print("SQL ANALYSIS COMPLETE - Database saved to sql/insightflow.db")
print(f"{'=' * 70}")
