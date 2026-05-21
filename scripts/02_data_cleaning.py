import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

df = pd.read_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\processed\\insightflow_master.csv')

print("=" * 60)
print("DATA CLEANING REPORT")
print("=" * 60)

print(f"\n1. Initial Shape: {df.shape}")

print(f"\n2. Duplicate Check:")
dup_count = df.duplicated().sum()
print(f"   Duplicate rows: {dup_count}")
if dup_count > 0:
    df = df.drop_duplicates()
    print(f"   Removed {dup_count} duplicates")

print(f"\n3. Data Types:")
for col in df.columns:
    print(f"   {col}: {df[col].dtype}")

print(f"\n4. Missing Values:")
missing = df.isnull().sum()
missing = missing[missing > 0]
if len(missing) == 0:
    print("   No missing values found")
else:
    print(missing.to_string())

print(f"\n5. Date Columns Check:")
df['order_date'] = pd.to_datetime(df['order_date'])
print(f"   Date range: {df['order_date'].min()} to {df['order_date'].max()}")

print(f"\n6. Numeric Columns Summary:")
numeric_cols = df.select_dtypes(include=[np.number]).columns
print(df[numeric_cols].describe().to_string())

print(f"\n7. Categorical Columns Summary:")
categ_cols = ['product_category', 'region', 'loyalty_tier', 'churn_risk_category',
              'engagement_score', 'discount_dependency_score', 'purchase_frequency_score',
              'return_behavior_score', 'payment_method']
for col in categ_cols:
    print(f"\n   {col}:")
    print(f"   {df[col].value_counts().to_string()}")

print(f"\n8. Outlier Check (99th percentile):")
for col in ['final_price', 'total_revenue', 'clv']:
    p99 = df[col].quantile(0.99)
    p01 = df[col].quantile(0.01)
    print(f"   {col}: 1%={p01:.2f}, 99%={p99:.2f}")

df.to_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\processed\\insightflow_clean.csv', index=False)
print(f"\n{'=' * 60}")
print(f"CLEAN DATA SAVED: data/processed/insightflow_clean.csv")
print(f"Final Shape: {df.shape}")
print(f"{'=' * 60}")
