import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# ── LOAD DATA ──────────────────────────────────────────────
df = pd.read_csv(r'C:\Users\win 10\Desktop\InsightFlow\data\processed\insightflow_master.csv')
customers = df.drop_duplicates(subset='customer_id').copy()

# ── BASE METRICS ───────────────────────────────────────────
total_customers     = len(customers)
total_revenue       = customers['total_revenue'].sum()
avg_clv             = customers['clv'].mean()
high_risk           = (customers['churn_risk_category'] == 'High Risk').sum()
medium_risk         = (customers['churn_risk_category'] == 'Medium Risk').sum()
current_churn_rate  = high_risk / total_customers

print("=" * 60)
print("  INSIGHTFLOW — WHAT-IF BUSINESS SIMULATOR")
print("=" * 60)
print(f"\n CURRENT BUSINESS STATE")
print(f"  Total Customers     : {total_customers:,}")
print(f"  Total Revenue       : ${total_revenue:,.2f}")
print(f"  Avg Customer CLV    : ${avg_clv:,.2f}")
print(f"  High Risk Customers : {high_risk:,}")
print(f"  Current Churn Rate  : {current_churn_rate*100:.2f}%")

# ── SCENARIO 1 — CHURN REDUCTION ───────────────────────────
print("\n" + "=" * 60)
print("  SCENARIO 1: What if churn reduces by 10%?")
print("=" * 60)

saved_customers     = int(high_risk * 0.10)
new_churn_rate      = current_churn_rate * 0.90
revenue_recovered   = saved_customers * avg_clv

print(f"  Customers Saved     : {saved_customers:,}")
print(f"  New Churn Rate      : {new_churn_rate*100:.2f}%")
print(f"  Revenue Recovered   : ${revenue_recovered:,.2f}")

# ── SCENARIO 2 — LOYALTY IMPROVEMENT ──────────────────────
print("\n" + "=" * 60)
print("  SCENARIO 2: What if 20% of Bronze move to Silver?")
print("=" * 60)

bronze_customers    = (customers['loyalty_tier'] == 'Bronze').sum()
silver_avg_revenue  = customers[customers['loyalty_tier'] == 'Silver']['total_revenue'].mean()
bronze_avg_revenue  = customers[customers['loyalty_tier'] == 'Bronze']['total_revenue'].mean()
upgraded_customers  = int(bronze_customers * 0.20)
revenue_uplift      = upgraded_customers * (silver_avg_revenue - bronze_avg_revenue)

print(f"  Bronze Customers    : {bronze_customers:,}")
print(f"  Customers Upgraded  : {upgraded_customers:,}")
print(f"  Avg Revenue Uplift  : ${silver_avg_revenue - bronze_avg_revenue:,.2f} per customer")
print(f"  Total Revenue Gain  : ${revenue_uplift:,.2f}")

# ── SCENARIO 3 — REPEAT PURCHASE INCREASE ─────────────────
print("\n" + "=" * 60)
print("  SCENARIO 3: What if avg orders increase by 1?")
print("=" * 60)

avg_order_value     = customers['avg_order_value'].mean()
revenue_from_orders = total_customers * avg_order_value

print(f"  Avg Order Value     : ${avg_order_value:,.2f}")
print(f"  Additional Revenue  : ${revenue_from_orders:,.2f}")
print(f"  New Total Revenue   : ${total_revenue + revenue_from_orders:,.2f}")

# ── SCENARIO 4 — FULL RETENTION CAMPAIGN ──────────────────
print("\n" + "=" * 60)
print("  SCENARIO 4: What if all High Risk customers retained?")
print("=" * 60)

full_retention_revenue = high_risk * avg_clv

print(f"  High Risk Customers : {high_risk:,}")
print(f"  Revenue at Risk     : ${full_retention_revenue:,.2f}")
print(f"  If Fully Retained   : ${total_revenue + full_retention_revenue:,.2f}")

# ── SAVE RESULTS ───────────────────────────────────────────
results = {
    'Scenario': [
        'Current State',
        'Churn -10%',
        'Bronze to Silver Upgrade 20%',
        'Orders +1 per customer',
        'Full High Risk Retention'
    ],
    'Revenue Impact': [
        total_revenue,
        total_revenue + revenue_recovered,
        total_revenue + revenue_uplift,
        total_revenue + revenue_from_orders,
        total_revenue + full_retention_revenue
    ]
}

results_df = pd.DataFrame(results)
results_df.to_csv(r'C:\Users\win 10\Desktop\InsightFlow\outputs\reports\what_if_results.csv', index=False)

print("\n" + "=" * 60)
print("  Results saved to outputs/reports/what_if_results.csv")
print("  Done.")
print("=" * 60)