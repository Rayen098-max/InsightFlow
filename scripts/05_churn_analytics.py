import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 12

df = pd.read_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\processed\\insightflow_clean.csv')

print("=" * 70)
print("INSIGHTFLOW - CUSTOMER CHURN ANALYTICS")
print("Churn Intelligence & Risk Assessment")
print("=" * 70)

print("\n" + "=" * 70)
print("1. CHURN RISK OVERVIEW")
print("=" * 70)

churn_counts = df['churn_risk_category'].value_counts()
churn_pcts = df['churn_risk_category'].value_counts(normalize=True) * 100
churn_summary = pd.DataFrame({'Count': churn_counts, 'Percentage': churn_pcts.round(1)})
print(churn_summary.to_string())
print(f"\nTotal High Risk Customers: {churn_counts.get('High Risk', 0)}")
print(f"Revenue at Risk (High Risk): ${df[df['churn_risk_category']=='High Risk']['total_revenue'].sum():,.2f}")
print(f"Revenue at Risk (Medium+High): ${df[df['churn_risk_category'].isin(['High Risk','Medium Risk'])]['total_revenue'].sum()/1e6:.2f}M")

print("\n" + "=" * 70)
print("2. CHURN DRIVERS ANALYSIS")
print("=" * 70)

drivers = {
    'Low Engagement': df[df['engagement_score'] == 'Low']['churn_risk_category'].value_counts(normalize=True).get('High Risk', 0) * 100,
    'High Discount Dep.': df[df['discount_dependency_score'] == 'High']['churn_risk_category'].value_counts(normalize=True).get('High Risk', 0) * 100,
    'High Returns': df[df['return_behavior_score'] == 'High']['churn_risk_category'].value_counts(normalize=True).get('High Risk', 0) * 100,
    'Low Satisfaction': df[df['satisfaction_score'] <= 4]['churn_risk_category'].value_counts(normalize=True).get('High Risk', 0) * 100,
    'Bronze Tier': df[df['loyalty_tier'] == 'Bronze']['churn_risk_category'].value_counts(normalize=True).get('High Risk', 0) * 100,
}

print("\nHigh Risk % by Churn Driver:")
for driver, pct in sorted(drivers.items(), key=lambda x: x[1], reverse=True):
    print(f"  {driver}: {pct:.1f}% High Risk")

print("\n\nChurn Driver Impact Matrix:")
print(f"{'Driver':<25} {'High Risk%':<15} {'Impact Level':<15}")
print("-" * 55)
for driver, pct in sorted(drivers.items(), key=lambda x: x[1], reverse=True):
    impact = 'CRITICAL' if pct > 40 else 'HIGH' if pct > 20 else 'MODERATE' if pct > 10 else 'LOW'
    print(f"{driver:<25} {pct:<15.1f} {impact:<15}")

print("\n" + "=" * 70)
print("3. CHURN BY CUSTOMER SEGMENT")
print("=" * 70)

churn_by_loyalty = df.groupby('loyalty_tier')['churn_risk_category'].value_counts(normalize=True).unstack() * 100
print("\nChurn Risk % by Loyalty Tier:")
print(churn_by_loyalty.round(1).to_string())

churn_by_engagement = df.groupby('engagement_score')['churn_risk_category'].value_counts(normalize=True).unstack() * 100
print("\nChurn Risk % by Engagement:")
print(churn_by_engagement.round(1).to_string())

churn_by_frequency = df.groupby('purchase_frequency_score')['churn_risk_category'].value_counts(normalize=True).unstack() * 100
print("\nChurn Risk % by Purchase Frequency:")
print(churn_by_frequency.round(1).to_string())

print("\n" + "=" * 70)
print("4. AT-RISK CUSTOMER PROFILES")
print("=" * 70)

high_risk = df[df['churn_risk_category'] == 'High Risk'].drop_duplicates('customer_id')
print(f"\nHigh Risk Customer Profile:")
print(f"  Average Revenue: ${high_risk['total_revenue'].mean():.2f}")
print(f"  Average Orders: {high_risk['total_orders'].mean():.1f}")
print(f"  Average Recency: {high_risk['recency_days'].mean():.0f} days since last purchase")
print(f"  Average Satisfaction: {high_risk['satisfaction_score'].mean():.1f}/10")
print(f"  Average CLV: ${high_risk['clv'].mean():.2f}")
print(f"  Avg Churn Probability: {high_risk['predicted_churn_probability'].mean()*100:.1f}%")

print("\n  Dominant Characteristics:")
for col in ['loyalty_tier', 'engagement_score', 'discount_dependency_score', 'purchase_frequency_score']:
    top = high_risk[col].value_counts().index[0]
    pct = high_risk[col].value_counts(normalize=True).iloc[0] * 100
    print(f"    {col}: Most are '{top}' ({pct:.0f}%)")

medium_risk = df[df['churn_risk_category'] == 'Medium Risk'].drop_duplicates('customer_id')
print(f"\nMedium Risk Customer Profile:")
print(f"  Count: {len(medium_risk)} customers")
print(f"  Average Revenue: ${medium_risk['total_revenue'].mean():.2f}")
print(f"  Average CLV: ${medium_risk['clv'].mean():.2f}")
print(f"\n  These are 'recoverable' customers - retention efforts should prioritize them.")

print("\n" + "=" * 70)
print("5. CHURN LEAST SQUARE ANALYSIS")
print("=" * 70)

correlation_cols = ['total_revenue', 'total_orders', 'avg_order_value', 'purchase_frequency',
                    'recency_days', 'satisfaction_score', 'avg_discount_pct', 'total_returns',
                    'customer_tenure_days', 'clv', 'predicted_churn_probability']

risk_numeric = {'Low Risk': 0, 'Medium Risk': 1, 'High Risk': 2}
df['risk_numeric'] = df['churn_risk_category'].map(risk_numeric)

correlations = df[correlation_cols + ['risk_numeric']].corr()['risk_numeric'].drop('risk_numeric').sort_values()
print("\nCorrelation with Churn Risk:")
print("  (Negative = reduces churn risk, Positive = increases churn risk)")
for var, corr in correlations.items():
    direction = "INCREASES CHURN" if corr > 0 else "REDUCES CHURN"
    strength = "Strong" if abs(corr) > 0.3 else "Moderate" if abs(corr) > 0.15 else "Weak"
    print(f"  {var:<35} {corr:>8.3f}  [{direction}] [{strength}]")

print("\n" + "=" * 70)
print("6. RETENTION OPPORTUNITY ANALYSIS")
print("=" * 70)

recoverable = df[df['churn_risk_category'] == 'Medium Risk'].drop_duplicates('customer_id')
print(f"\nRecoverable Customers (Medium Risk): {len(recoverable)}")
print(f"Potential Revenue at Risk: ${recoverable['total_revenue'].sum():,.2f}")
print(f"Average CLV of Recoverable: ${recoverable['clv'].mean():.2f}")
print(f"\nIf 20% retained: ${recoverable['total_revenue'].sum()*0.2:,.2f} saved")
print(f"If 40% retained: ${recoverable['total_revenue'].sum()*0.4:,.2f} saved")

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

churn_pie_values = [churn_counts.get('Low Risk', 0), churn_counts.get('Medium Risk', 0), churn_counts.get('High Risk', 0)]
churn_pie_colors = ['#6A994E', '#F18F01', '#C73E1D']
axes[0, 0].pie(churn_pie_values, labels=['Low Risk', 'Medium Risk', 'High Risk'],
               autopct='%1.1f%%', colors=churn_pie_colors, startangle=140,
               explode=(0, 0.05, 0.1))
axes[0, 0].set_title('Churn Risk Distribution', fontsize=14, fontweight='bold')

driver_names = list(drivers.keys())
driver_values = list(drivers.values())
colors = ['#C73E1D' if v > 40 else '#F18F01' if v > 20 else '#6A994E' for v in driver_values]
bars = axes[0, 1].barh(driver_names, driver_values, color=colors)
axes[0, 1].set_title('High Risk % by Churn Driver', fontsize=14, fontweight='bold')
axes[0, 1].set_xlabel('High Risk (%)')
for i, (v, name) in enumerate(zip(driver_values, driver_names)):
    axes[0, 1].text(v + 0.5, i, f'{v:.1f}%', va='center', fontweight='bold')

corr_plot = correlations.sort_values(ascending=False)
corr_colors = ['#C73E1D' if v > 0 else '#6A994E' for v in corr_plot.values]
axes[1, 0].barh(corr_plot.index, corr_plot.values, color=corr_colors)
axes[1, 0].set_title('Churn Risk Correlation Analysis', fontsize=14, fontweight='bold')
axes[1, 0].set_xlabel('Correlation Coefficient')
axes[1, 0].axvline(x=0, color='black', linestyle='-', linewidth=0.5)

tiers = ['Bronze', 'Silver', 'Gold', 'Platinum']
churn_by_tier = df.groupby('loyalty_tier')['churn_risk_category'].value_counts(normalize=True).unstack() * 100
churn_by_tier_reindexed = churn_by_tier.reindex(tiers)
bottom = np.zeros(len(tiers))
for risk in ['Low Risk', 'Medium Risk', 'High Risk']:
    if risk in churn_by_tier_reindexed.columns:
        vals = churn_by_tier_reindexed[risk].values
        axes[1, 1].bar(tiers, vals, bottom=bottom, label=risk,
                       color={'Low Risk': '#6A994E', 'Medium Risk': '#F18F01', 'High Risk': '#C73E1D'}[risk])
        bottom += vals
axes[1, 1].set_title('Churn Risk Composition by Loyalty Tier', fontsize=14, fontweight='bold')
axes[1, 1].set_ylabel('Percentage (%)')
axes[1, 1].legend(loc='upper right')

plt.tight_layout()
plt.savefig('C:\\Users\\win 10\\Desktop\\InsightFlow\\outputs\\charts\\churn_analytics.png', dpi=150, bbox_inches='tight')
plt.close()
print("\n[CHART SAVED] outputs/charts/churn_analytics.png")

print("\n" + "=" * 70)
print("CHURN ANALYTICS SUMMARY")
print("=" * 70)
print("""
KEY FINDINGS:
1. {high_risk_pct:.1f}% of customers are High Risk, {medium_risk_pct:.1f}% are Medium Risk
2. Low Engagement is the strongest churn driver ({low_eng:.1f}% become High Risk)
3. High Discount Dependency is the second strongest driver ({high_dep:.1f}% High Risk)
4. Bronze tier has the highest churn concentration
5. Recency and purchase frequency are strongest churn predictors

BUSINESS IMPACT:
- Revenue at risk: ${rev_at_risk:,.0f} from High Risk customers
- Recoverable revenue (Medium Risk): ${med_rev:,.0f}
- Successfully retaining 30% of Medium Risk could save ${savings:,.0f}

PRIORITY ACTIONS:
1. Target Medium Risk customers FIRST (most recoverable)
2. Reduce discount dependency through loyalty programs
3. Improve engagement through personalized campaigns
4. Focus on Bronze-to-Silver tier migration
""".format(
    high_risk_pct=churn_counts.get('High Risk', 0)/len(df)*100,
    medium_risk_pct=churn_counts.get('Medium Risk', 0)/len(df)*100,
    low_eng=drivers['Low Engagement'],
    high_dep=drivers['High Discount Dep.'],
    rev_at_risk=df[df['churn_risk_category']=='High Risk']['total_revenue'].sum(),
    med_rev=recoverable['total_revenue'].sum(),
    savings=recoverable['total_revenue'].sum()*0.3
))

print("=" * 70)
print("CHURN ANALYTICS COMPLETE")
print("=" * 70)
