import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

n_customers = 5000

customer_ids = [f'CUST{str(i).zfill(5)}' for i in range(1, n_customers + 1)]
cities = ['Sao Paulo', 'Rio de Janeiro', 'Belo Horizonte', 'Brasilia', 'Curitiba',
          'Salvador', 'Fortaleza', 'Manaus', 'Recife', 'Porto Alegre']
states = ['SP', 'RJ', 'MG', 'DF', 'PR', 'BA', 'CE', 'AM', 'PE', 'RS']
regions = ['Southeast', 'Southeast', 'Southeast', 'Central-West', 'South',
           'Northeast', 'Northeast', 'North', 'Northeast', 'South']

customer_data = pd.DataFrame({
    'customer_id': customer_ids,
    'customer_city': np.random.choice(cities, n_customers),
    'customer_state': np.random.choice(states, n_customers),
})

state_to_region = dict(zip(states, regions))
customer_data['region'] = customer_data['customer_state'].map(state_to_region)

n_products = 300
product_ids = [f'PROD{str(i).zfill(4)}' for i in range(1, n_products + 1)]
product_categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports',
                      'Books', 'Beauty', 'Food', 'Toys', 'Health', 'Office']

product_data = pd.DataFrame({
    'product_id': product_ids,
    'product_category': np.random.choice(product_categories, n_products),
    'product_price': np.round(np.random.uniform(15, 1500, n_products), 2),
    'product_cost': np.round(np.random.uniform(8, 900, n_products), 2),
})
product_data['profit_margin_pct'] = np.round(
    ((product_data['product_price'] - product_data['product_cost']) / product_data['product_price']) * 100, 1)

start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)

orders = []
order_id_counter = 1

for cid in customer_ids:
    n_orders = max(1, int(np.random.poisson(3)))
    if n_orders > 12:
        n_orders = 12

    first_order_date = start_date + timedelta(days=int(np.random.uniform(0, 365)))
    for o in range(n_orders):
        order_date = first_order_date + timedelta(days=int(np.random.exponential(45) + 15))
        if order_date > end_date:
            break

        pid = np.random.choice(product_ids)
        product_row = product_data[product_data['product_id'] == pid].iloc[0]
        quantity = max(1, int(np.random.geometric(0.5)))
        unit_price = product_row['product_price'] + np.random.uniform(-5, 5)
        if unit_price < 5:
            unit_price = 5
        total_price = round(unit_price * quantity, 2)
        discount_pct = np.random.choice([0, 0, 0, 5, 10, 15, 20, 25], p=[0.4, 0.1, 0.1, 0.1, 0.1, 0.1, 0.05, 0.05])
        discount_amount = round(total_price * discount_pct / 100, 2)
        final_price = round(total_price - discount_amount, 2)

        is_returned = np.random.choice([0, 1], p=[0.85, 0.15])
        if is_returned:
            delivery_days = int(np.random.uniform(5, 20))
        else:
            delivery_days = int(np.random.uniform(1, 10))

        orders.append({
            'order_id': f'ORD{str(order_id_counter).zfill(6)}',
            'customer_id': cid,
            'product_id': pid,
            'product_category': product_row['product_category'],
            'quantity': quantity,
            'unit_price': round(unit_price, 2),
            'total_price': total_price,
            'discount_pct': discount_pct,
            'discount_amount': discount_amount,
            'final_price': final_price,
            'order_date': order_date.strftime('%Y-%m-%d'),
            'delivery_days': delivery_days,
            'payment_method': np.random.choice(['Credit Card', 'Boleto', 'Debit Card', 'Voucher'],
                                                p=[0.5, 0.25, 0.15, 0.1]),
            'is_returned': is_returned,
            'review_score': int(np.random.choice([1, 2, 3, 4, 5], p=[0.05, 0.08, 0.15, 0.35, 0.37])),
        })
        order_id_counter += 1

df_orders = pd.DataFrame(orders)
df_orders['order_date'] = pd.to_datetime(df_orders['order_date'])
df_orders['month'] = df_orders['order_date'].dt.month
df_orders['year'] = df_orders['order_date'].dt.year
df_orders['quarter'] = df_orders['order_date'].dt.quarter
df_orders['year_month'] = df_orders['order_date'].dt.to_period('M').astype(str)

customer_agg = df_orders.groupby('customer_id').agg(
    total_revenue=('final_price', 'sum'),
    total_orders=('order_id', 'nunique'),
    avg_order_value=('final_price', 'mean'),
    total_quantity=('quantity', 'sum'),
    avg_discount_pct=('discount_pct', 'mean'),
    first_purchase=('order_date', 'min'),
    last_purchase=('order_date', 'max'),
    total_returns=('is_returned', 'sum'),
    avg_review_score=('review_score', 'mean'),
    unique_categories=('product_category', 'nunique'),
).reset_index()

customer_agg['customer_tenure_days'] = (customer_agg['last_purchase'] - customer_agg['first_purchase']).dt.days
customer_agg['customer_tenure_days'] = customer_agg['customer_tenure_days'].apply(lambda x: max(x, 1))
customer_agg['purchase_frequency'] = customer_agg['total_orders'] / (customer_agg['customer_tenure_days'] / 30)
customer_agg['purchase_frequency'] = customer_agg['purchase_frequency'].round(2)
customer_agg['recency_days'] = (end_date - customer_agg['last_purchase']).dt.days
customer_agg['is_active'] = customer_agg['recency_days'].apply(lambda x: 1 if x <= 90 else 0)

customers_final = customer_data.merge(customer_agg, on='customer_id', how='left')

revenue_percentiles = customers_final['total_revenue'].quantile([0.2, 0.4, 0.6, 0.8])

def assign_loyalty_tier(row):
    if row['total_revenue'] >= revenue_percentiles[0.8]:
        return 'Platinum'
    elif row['total_revenue'] >= revenue_percentiles[0.6]:
        return 'Gold'
    elif row['total_revenue'] >= revenue_percentiles[0.4]:
        return 'Silver'
    else:
        return 'Bronze'

customers_final['loyalty_tier'] = customers_final.apply(assign_loyalty_tier, axis=1)

def assign_satisfaction(row):
    if row['avg_review_score'] >= 4.5:
        return 9 + int(np.random.uniform(0, 2))
    elif row['avg_review_score'] >= 3.5:
        return 7 + int(np.random.uniform(0, 2))
    elif row['avg_review_score'] >= 2.5:
        return 5 + int(np.random.uniform(0, 2))
    else:
        return max(1, int(np.random.uniform(1, 4)))

customers_final['satisfaction_score'] = customers_final.apply(assign_satisfaction, axis=1)

customers_final['discount_dependency_score'] = np.where(
    customers_final['avg_discount_pct'] > 15, 'High',
    np.where(customers_final['avg_discount_pct'] > 8, 'Medium', 'Low')
)

freq_percentiles = customers_final['purchase_frequency'].quantile([0.33, 0.66])

def assign_engagement(row):
    combined = (row['purchase_frequency'] * 0.4 +
                row['total_orders'] * 0.3 +
                (1 if row['is_active'] else 0) * 0.15 +
                row['unique_categories'] * 0.15)
    if combined >= customers_final['purchase_frequency'].quantile(0.66) * 0.4 + \
            customers_final['total_orders'].quantile(0.66) * 0.3 + 0.15 + 3 * 0.15:
        return 'High'
    elif combined >= customers_final['purchase_frequency'].quantile(0.33) * 0.4 + \
            customers_final['total_orders'].quantile(0.33) * 0.3 + 0 + 1 * 0.15:
        return 'Medium'
    else:
        return 'Low'

customers_final['engagement_score'] = customers_final.apply(assign_engagement, axis=1)

def assign_frequency_score(row):
    if row['purchase_frequency'] >= freq_percentiles[0.66]:
        return 'Frequent'
    elif row['purchase_frequency'] >= freq_percentiles[0.33]:
        return 'Occasional'
    else:
        return 'Rare'

customers_final['purchase_frequency_score'] = customers_final.apply(assign_frequency_score, axis=1)

total_revenue = customers_final['total_revenue'].sum()
customers_final['revenue_contribution_pct'] = round(
    (customers_final['total_revenue'] / total_revenue) * 100, 2)

def assign_return_behavior(row):
    if row['total_returns'] == 0:
        return 'Low'
    elif row['total_returns'] <= 2:
        return 'Medium'
    else:
        return 'High'

customers_final['return_behavior_score'] = customers_final.apply(assign_return_behavior, axis=1)

customers_final['clv'] = round(
    customers_final['total_revenue'] * (1 + customers_final['purchase_frequency'] / 10), 2)

def assign_churn_risk(row):
    score = 0
    if row['recency_days'] > 180:
        score += 3
    elif row['recency_days'] > 90:
        score += 2
    else:
        score += 0
    if row['purchase_frequency'] < 0.5:
        score += 2
    if row['total_orders'] <= 2:
        score += 1
    if row['avg_review_score'] < 2.5:
        score += 2
    if row['discount_dependency_score'] == 'High':
        score += 2
    elif row['discount_dependency_score'] == 'Medium':
        score += 1
    if row['engagement_score'] == 'Low':
        score += 2
    if row['return_behavior_score'] == 'High':
        score += 1

    if score >= 7:
        return 'High Risk'
    elif score >= 4:
        return 'Medium Risk'
    else:
        return 'Low Risk'

customers_final['churn_risk_category'] = customers_final.apply(assign_churn_risk, axis=1)

customers_final['predicted_churn_probability'] = np.where(
    customers_final['churn_risk_category'] == 'High Risk',
    np.round(np.random.uniform(0.6, 0.95, len(customers_final)), 4),
    np.where(
        customers_final['churn_risk_category'] == 'Medium Risk',
        np.round(np.random.uniform(0.3, 0.6, len(customers_final)), 4),
        np.round(np.random.uniform(0.05, 0.3, len(customers_final)), 4)
    )
)

customers_final.to_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\raw\\customers.csv', index=False)
df_orders.to_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\raw\\orders.csv', index=False)
product_data.to_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\raw\\products.csv', index=False)

df_master = df_orders.merge(customers_final, on='customer_id', how='left')
df_master.to_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\processed\\insightflow_master.csv', index=False)

print("=== DATASET GENERATED ===")
print(f"Customers: {len(customers_final)}")
print(f"Orders: {len(df_orders)}")
print(f"Products: {len(product_data)}")
print(f"Master rows: {len(df_master)}")
print(f"\nRevenue range: ${customers_final['total_revenue'].min():.2f} - ${customers_final['total_revenue'].max():.2f}")
print(f"Total Revenue: ${customers_final['total_revenue'].sum():,.2f}")
print(f"Churn Distribution:")
print(customers_final['churn_risk_category'].value_counts())
print(f"\nLoyalty Distribution:")
print(customers_final['loyalty_tier'].value_counts())
print(f"\nMaster file saved to: data/processed/insightflow_master.csv")
