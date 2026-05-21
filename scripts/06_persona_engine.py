import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (14, 8)
plt.rcParams['font.size'] = 12

df = pd.read_csv('C:\\Users\\win 10\\Desktop\\InsightFlow\\data\\processed\\insightflow_clean.csv')
customers = df.drop_duplicates('customer_id').copy()

print("=" * 70)
print("INSIGHTFLOW - CUSTOMER PERSONA ENGINE")
print("Business-Centric Customer Segmentation")
print("=" * 70)

def assign_persona(row):
    is_platinum = row['loyalty_tier'] == 'Platinum'
    is_gold = row['loyalty_tier'] == 'Gold'
    is_platinum_gold = is_platinum or is_gold
    high_engagement = row['engagement_score'] == 'High'
    low_risk = row['churn_risk_category'] == 'Low Risk'
    high_revenue = row['total_revenue'] > customers['total_revenue'].median()
    high_discount = row['discount_dependency_score'] == 'High'
    med_discount = row['discount_dependency_score'] == 'Medium'
    high_risk = row['churn_risk_category'] == 'High Risk'
    med_risk = row['churn_risk_category'] == 'Medium Risk'
    seasonal = row['purchase_frequency_score'] == 'Occasional'
    rare = row['purchase_frequency_score'] == 'Rare'
    medium_revenue = (row['total_revenue'] > customers['total_revenue'].quantile(0.4)) & \
                     (row['total_revenue'] <= customers['total_revenue'].quantile(0.7))

    if is_platinum_gold and low_risk and high_engagement:
        return 'Loyal Premium Buyers', 1
    if high_discount and (med_discount or rare) and not is_platinum_gold:
        return 'Discount Hunters', 2
    if rare and not high_risk and medium_revenue:
        return 'Seasonal Shoppers', 3
    if high_risk or (med_risk and rare and not is_platinum_gold):
        return 'At-Risk Customers', 4
    if medium_revenue and high_engagement and not is_platinum_gold:
        return 'High Potential Customers', 5
    if is_platinum_gold and high_engagement:
        return 'Loyal Premium Buyers', 1
    if rare and not high_risk:
        return 'Seasonal Shoppers', 3
    if med_risk and not is_platinum_gold:
        return 'At-Risk Customers', 4
    if high_engagement and medium_revenue:
        return 'High Potential Customers', 5
    return 'Loyal Premium Buyers' if is_platinum_gold else \
           'Discount Hunters' if med_discount else \
           'Seasonal Shoppers' if seasonal else \
           'At-Risk Customers' if med_risk else \
           'High Potential Customers', 5

customers[['persona', 'persona_order']] = customers.apply(
    lambda row: pd.Series(assign_persona(row)), axis=1)

persona_descriptions = {
    'Loyal Premium Buyers': {
        'description': 'High-value customers with consistent purchase behavior, strong engagement, and low churn risk. They are the backbone of revenue.',
        'behavior': 'Frequent purchases, high order values, low discount dependency, high satisfaction scores, minimal returns.',
        'strategy': 'Exclusive VIP program, early access to new products, premium customer service, referral rewards, personalized recommendations.',
        'value': 'Highest CLV, strongest retention, brand ambassadors.'
    },
    'Discount Hunters': {
        'description': 'Price-sensitive customers who primarily purchase during sales and promotions. High discount dependency signals weak brand loyalty.',
        'behavior': 'High discount utilization, lower average spend, inconsistent purchase timing, moderate return rates.',
        'strategy': 'Tiered loyalty rewards instead of discounts, bundle deals, limited-time offers, subscription model exploration.',
        'value': 'Moderate revenue, high volume potential, but expensive to retain through discounts.'
    },
    'Seasonal Shoppers': {
        'description': 'Infrequent buyers who purchase during specific periods (holidays, events, seasons). Irregular engagement pattern.',
        'behavior': 'Long gaps between purchases, average order values, triggered by external events rather than brand loyalty.',
        'strategy': 'Re-engagement campaigns before peak seasons, seasonal previews, reminder-based marketing, event-driven offers.',
        'value': 'Moderate CLV, growth potential if conversion frequency increases.'
    },
    'At-Risk Customers': {
        'description': 'Customers showing strong churn signals: low engagement, high recency, declining purchases. Immediate intervention needed.',
        'behavior': 'Long inactivity, low purchase frequency, higher return rates, lower satisfaction, high discount dependency.',
        'strategy': 'Win-back campaigns, personalized offers, feedback surveys, priority support, reactivation incentives.',
        'value': 'Currently low, but recovery prevents revenue loss and acquisition cost.'
    },
    'High Potential Customers': {
        'description': 'Customers with good engagement but not yet premium. Strong upward mobility potential with right strategy.',
        'behavior': 'Above-average engagement, moderate revenue, good satisfaction, not yet in top tier but showing positive signals.',
        'strategy': 'Tier upgrade incentives, personalized growth recommendations, loyalty enrollment, premium sampling.',
        'value': 'Future premium segment. Highest ROI for development investment.'
    }
}

persona_counts = customers['persona'].value_counts()
print(f"\nPersona Distribution:")
for persona in ['Loyal Premium Buyers', 'Discount Hunters', 'Seasonal Shoppers', 'At-Risk Customers', 'High Potential Customers']:
    count = persona_counts.get(persona, 0)
    pct = count / len(customers) * 100
    print(f"  {persona:<28} {count:>5} ({pct:>5.1f}%)")

print("\n" + "=" * 70)
print("PERSONA PROFILES")
print("=" * 70)

persona_order = ['Loyal Premium Buyers', 'High Potential Customers', 'Seasonal Shoppers', 'Discount Hunters', 'At-Risk Customers']

for persona in persona_order:
    desc = persona_descriptions[persona]
    segment = customers[customers['persona'] == persona]
    print(f"\n{'-' * 70}")
    print(f"PERSONA: {persona.upper()}")
    print(f"{'-' * 70}")
    print(f"  Description: {desc['description']}")
    print(f"  Behavior: {desc['behavior']}")
    print(f"  Strategy: {desc['strategy']}")
    print(f"  Business Value: {desc['value']}")
    print(f"\n  Segment Stats:")
    print(f"    Customers: {len(segment)}")
    print(f"    Avg Revenue: ${segment['total_revenue'].mean():,.2f}")
    print(f"    Avg Orders: {segment['total_orders'].mean():.1f}")
    print(f"    Avg CLV: ${segment['clv'].mean():,.2f}")
    print(f"    Avg Satisfaction: {segment['satisfaction_score'].mean():.1f}/10")
    print(f"    Avg Discount: {segment['avg_discount_pct'].mean():.1f}%")
    print(f"    Avg Churn Prob: {segment['predicted_churn_probability'].mean()*100:.1f}%")

print(f"\n{'=' * 70}")
print("PERSONA-BASED BUSINESS STRATEGY")
print("=" * 70)

strategies = {
    'Loyal Premium Buyers': {
        'retention': 'Maintain. Invest in VIP experience. Protect this segment at all costs.',
        'growth': 'Referral programs, premium cross-sell, brand advocacy initiatives.',
        'kpi': 'NPS score, retention rate, referral conversion.'
    },
    'High Potential Customers': {
        'retention': 'Develop. Focus on tier upgrades. Personalized engagement.',
        'growth': 'Loyalty enrollment, product discovery, premium sampling.',
        'kpi': 'Tier upgrade rate, engagement growth, purchase frequency increase.'
    },
    'Seasonal Shoppers': {
        'retention': 'Convert. Increase purchase frequency through targeted campaigns.',
        'growth': 'Seasonal reminders, event-based offers, subscription exploration.',
        'kpi': 'Purchase frequency growth, re-activation rate, seasonal conversion.'
    },
    'Discount Hunters': {
        'retention': 'Transform. Reduce discount dependency through value-based loyalty.',
        'growth': 'Tiered loyalty, bundle economics, subscription model.',
        'kpi': 'Discount dependency reduction, loyalty enrollment, AOV growth.'
    },
    'At-Risk Customers': {
        'retention': 'Rescue. Immediate win-back campaigns. Priority re-engagement.',
        'growth': 'Recovery offers, feedback-driven improvements, reactivation.',
        'kpi': 'Win-back rate, recovery revenue, churn reduction.'
    }
}

print(f"\nStrategy Matrix:")
print(f"{'Persona':<28} {'Strategy':<12} {'Primary Action':<40}")
print("-" * 80)
for persona in persona_order:
    strat = strategies[persona]
    print(f"{persona:<28} {'Retention':<12} {strat['retention']:<40}")
    print(f"{'':<28} {'Growth':<12} {strat['growth']:<40}")
    print(f"{'':<28} {'KPI':<12} {strat['kpi']:<40}")
    print()

fig, axes = plt.subplots(1, 2, figsize=(16, 7))

revenue_by_persona = customers.groupby('persona')['total_revenue'].mean().reindex(persona_order)
colors_persona = ['#1A1A2E', '#D4AF37', '#6A994E', '#F18F01', '#C73E1D']
bars = axes[0].bar(revenue_by_persona.index, revenue_by_persona.values, color=colors_persona, edgecolor='white', linewidth=1.5)
axes[0].set_title('Average Revenue by Persona', fontsize=14, fontweight='bold')
axes[0].set_ylabel('Avg Revenue ($)')
axes[0].tick_params(axis='x', rotation=20)
axes[0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for i, (idx, val) in enumerate(revenue_by_persona.items()):
    axes[0].text(i, val + 100, f'${val:,.0f}', ha='center', fontweight='bold', fontsize=10)

size_by_persona = customers.groupby('persona').size().reindex(persona_order)
axes[1].pie(size_by_persona.values, labels=[f'{l}\n({v})' for l, v in zip(size_by_persona.index, size_by_persona.values)],
            autopct='%1.1f%%', colors=colors_persona, startangle=140,
            explode=[0.05 if l == 'At-Risk Customers' else 0.03 for l in size_by_persona.index])
axes[1].set_title('Customer Persona Distribution', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('C:\\Users\\win 10\\Desktop\\InsightFlow\\outputs\\charts\\customer_personas.png', dpi=150, bbox_inches='tight')
plt.close()
print("[CHART SAVED] outputs/charts/customer_personas.png")

clv_by_persona = customers.groupby('persona')['clv'].mean().reindex(persona_order)
print(f"\nCLV by Persona:")
for p in persona_order:
    print(f"  {p:<28} ${clv_by_persona[p]:>8,.2f}")

print(f"\n{'=' * 70}")
print(f"PERSONA ENGINE COMPLETE - 5 Personas Created")
print(f"{'=' * 70}")
