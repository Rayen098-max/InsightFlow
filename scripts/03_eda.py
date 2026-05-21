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
df['order_date'] = pd.to_datetime(df['order_date'])

print("=" * 70)
print("INSIGHTFLOW - EXPLORATORY DATA ANALYSIS")
print("Business Intelligence Report")
print("=" * 70)

print("\n" + "=" * 70)
print("SECTION 1: REVENUE ANALYSIS")
print("=" * 70)

total_revenue = df['final_price'].sum()
avg_order_value = df['final_price'].mean()
total_orders = df['order_id'].nunique()
unique_customers = df['customer_id'].nunique()

print(f"\nTotal Revenue: ${total_revenue:,.2f}")
print(f"Total Orders: {total_orders}")
print(f"Unique Customers: {unique_customers}")
print(f"Average Order Value: ${avg_order_value:.2f}")
print(f"Revenue per Customer: ${total_revenue/unique_customers:.2f}")

df['order_month'] = df['order_date'].dt.to_period('M').astype(str)
monthly_revenue = df.groupby('order_month')['final_price'].sum().reset_index()
print(f"\nMonthly Revenue Trend:")
print(monthly_revenue.to_string(index=False))

revenue_by_category = df.groupby('product_category')['final_price'].sum().sort_values(ascending=False)
print(f"\nRevenue by Category:")
print(revenue_by_category.to_string())

revenue_by_region = df.groupby('region')['final_price'].sum().sort_values(ascending=False)
print(f"\nRevenue by Region:")
print(revenue_by_region.to_string())

revenue_by_quarter = df.groupby(['year', 'quarter'])['final_price'].sum()
print(f"\nRevenue by Quarter:")
print(revenue_by_quarter.to_string())

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

monthly_revenue_sorted = monthly_revenue.sort_values('order_month')
axes[0, 0].plot(monthly_revenue_sorted['order_month'], monthly_revenue_sorted['final_price'],
                marker='o', color='#2E86AB', linewidth=2)
axes[0, 0].set_title('Monthly Revenue Trend', fontsize=14, fontweight='bold')
axes[0, 0].set_xlabel('Month')
axes[0, 0].set_ylabel('Revenue ($)')
axes[0, 0].tick_params(axis='x', rotation=45)
axes[0, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

colors = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#3B1F2B', '#6A994E',
          '#BC4A9C', '#F7B801', '#003049', '#D62828']
bars1 = axes[0, 1].bar(revenue_by_category.index, revenue_by_category.values, color=colors[:10])
axes[0, 1].set_title('Revenue by Product Category', fontsize=14, fontweight='bold')
axes[0, 1].set_ylabel('Revenue ($)')
axes[0, 1].tick_params(axis='x', rotation=45)
axes[0, 1].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

bars2 = axes[1, 0].bar(revenue_by_region.index, revenue_by_region.values,
                        color=['#2E86AB', '#A23B72', '#F18F01', '#C73E1D', '#3B1F2B'])
axes[1, 0].set_title('Revenue by Region', fontsize=14, fontweight='bold')
axes[1, 0].set_ylabel('Revenue ($)')
axes[1, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

for i, v in enumerate(revenue_by_region.values):
    axes[1, 0].text(i, v + 10000, f'${v:,.0f}', ha='center', fontweight='bold', fontsize=10)

payment_revenue = df.groupby('payment_method')['final_price'].sum().sort_values(ascending=False)
axes[1, 1].pie(payment_revenue.values, labels=payment_revenue.index, autopct='%1.1f%%',
               colors=['#2E86AB', '#A23B72', '#F18F01', '#6A994E'], startangle=140)
axes[1, 1].set_title('Revenue by Payment Method', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('C:\\Users\\win 10\\Desktop\\InsightFlow\\outputs\\charts\\revenue_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("\n[CHART SAVED] outputs/charts/revenue_analysis.png")

print("\n" + "=" * 70)
print("SECTION 2: CUSTOMER BEHAVIOR ANALYSIS")
print("=" * 70)

churn_dist = df['churn_risk_category'].value_counts()
print(f"\nChurn Risk Distribution:")
print(churn_dist.to_string())
print(f"\nHigh Risk Customers: {churn_dist.get('High Risk', 0)} ({churn_dist.get('High Risk', 0)/len(df)*100:.1f}%)")

loyalty_dist = df['loyalty_tier'].value_counts()
print(f"\nLoyalty Tier Distribution:")
print(loyalty_dist.to_string())

engagement_dist = df['engagement_score'].value_counts()
print(f"\nEngagement Distribution:")
print(engagement_dist.to_string())

avg_clv_by_tier = df.groupby('loyalty_tier')['clv'].mean().sort_values(ascending=False)
print(f"\nAverage CLV by Loyalty Tier:")
print(avg_clv_by_tier.to_string())

avg_revenue_by_tier = df.groupby('loyalty_tier')['total_revenue'].mean().sort_values(ascending=False)
print(f"\nAverage Revenue by Loyalty Tier:")
print(avg_revenue_by_tier.to_string())

returns_by_category = df.groupby('product_category')['is_returned'].mean().sort_values(ascending=False)
print(f"\nReturn Rate by Category:")
print(returns_by_category.to_string())

avg_review_by_category = df.groupby('product_category')['review_score'].mean().sort_values(ascending=False)
print(f"\nAverage Review Score by Category:")
print(avg_review_by_category.to_string())

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

churn_colors = {'Low Risk': '#6A994E', 'Medium Risk': '#F18F01', 'High Risk': '#C73E1D'}
churn_values = [churn_dist.get('Low Risk', 0), churn_dist.get('Medium Risk', 0), churn_dist.get('High Risk', 0)]
churn_labels = ['Low Risk', 'Medium Risk', 'High Risk']
bars3 = axes[0, 0].bar(churn_labels, churn_values, color=[churn_colors[l] for l in churn_labels])
axes[0, 0].set_title('Customer Churn Risk Distribution', fontsize=14, fontweight='bold')
axes[0, 0].set_ylabel('Number of Orders')
for i, v in enumerate(churn_values):
    axes[0, 0].text(i, v + 50, f'{v}', ha='center', fontweight='bold', fontsize=11)

loyalty_values = [loyalty_dist.get(tier, 0) for tier in ['Platinum', 'Gold', 'Silver', 'Bronze']]
loyalty_colors = ['#1A1A2E', '#D4AF37', '#A8A8A8', '#CD7F32']
axes[0, 1].pie(loyalty_values, labels=['Platinum', 'Gold', 'Silver', 'Bronze'],
               autopct='%1.1f%%', colors=loyalty_colors, startangle=140)
axes[0, 1].set_title('Customer Loyalty Distribution', fontsize=14, fontweight='bold')

clv_by_tier = [avg_clv_by_tier.get('Platinum', 0), avg_clv_by_tier.get('Gold', 0),
               avg_clv_by_tier.get('Silver', 0), avg_clv_by_tier.get('Bronze', 0)]
bars4 = axes[1, 0].bar(['Platinum', 'Gold', 'Silver', 'Bronze'], clv_by_tier, color=loyalty_colors)
axes[1, 0].set_title('Average CLV by Loyalty Tier', fontsize=14, fontweight='bold')
axes[1, 0].set_ylabel('CLV ($)')
axes[1, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))
for i, v in enumerate(clv_by_tier):
    axes[1, 0].text(i, v + 100, f'${v:,.0f}', ha='center', fontweight='bold', fontsize=10)

return_rates = returns_by_category.values * 100
bars5 = axes[1, 1].bar(returns_by_category.index, return_rates, color=colors[:10])
axes[1, 1].set_title('Return Rate by Category', fontsize=14, fontweight='bold')
axes[1, 1].set_ylabel('Return Rate (%)')
axes[1, 1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('C:\\Users\\win 10\\Desktop\\InsightFlow\\outputs\\charts\\customer_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("\n[CHART SAVED] outputs/charts/customer_analysis.png")

print("\n" + "=" * 70)
print("SECTION 3: PRODUCT & SALES ANALYSIS")
print("=" * 70)

top_products = df.groupby('product_category').agg(
    total_quantity=('quantity', 'sum'),
    total_revenue=('final_price', 'sum'),
    avg_price=('unit_price', 'mean')
).sort_values('total_revenue', ascending=False)
print(f"\nProduct Category Performance:")
print(top_products.to_string())

avg_discount_by_category = df.groupby('product_category')['discount_pct'].mean().sort_values(ascending=False)
print(f"\nAverage Discount % by Category:")
print(avg_discount_by_category.to_string())

seasonal = df.groupby('month')['final_price'].sum()
print(f"\nSeasonal Revenue (by Month):")
print(seasonal.to_string())

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

top_cat = top_products.head(7)
x = range(len(top_cat))
axes[0, 0].bar(x, top_cat['total_revenue'].values, color=colors[:7])
axes[0, 0].set_xticks(x)
axes[0, 0].set_xticklabels(top_cat.index, rotation=45)
axes[0, 0].set_title('Top Categories by Revenue', fontsize=14, fontweight='bold')
axes[0, 0].set_ylabel('Revenue ($)')
axes[0, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

avg_discount = avg_discount_by_category.sort_values(ascending=False)
axes[0, 1].barh(avg_discount.index, avg_discount.values, color=colors[:10])
axes[0, 1].set_title('Average Discount % by Category', fontsize=14, fontweight='bold')
axes[0, 1].set_xlabel('Avg Discount (%)')

axes[1, 0].plot(seasonal.index, seasonal.values, marker='o', color='#2E86AB', linewidth=2)
axes[1, 0].set_title('Seasonal Revenue Pattern', fontsize=14, fontweight='bold')
axes[1, 0].set_xlabel('Month')
axes[1, 0].set_ylabel('Revenue ($)')
axes[1, 0].set_xticks(range(1, 13))
axes[1, 0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f'${x:,.0f}'))

review_dist = df['review_score'].value_counts().sort_index()
axes[1, 1].bar(review_dist.index, review_dist.values, color='#2E86AB', edgecolor='white')
axes[1, 1].set_title('Review Score Distribution', fontsize=14, fontweight='bold')
axes[1, 1].set_xlabel('Review Score')
axes[1, 1].set_ylabel('Count')
for i, v in enumerate(review_dist.values):
    axes[1, 1].text(i + 1, v + 50, str(v), ha='center', fontweight='bold')

plt.tight_layout()
plt.savefig('C:\\Users\\win 10\\Desktop\\InsightFlow\\outputs\\charts\\product_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("\n[CHART SAVED] outputs/charts/product_analysis.png")

print("\n" + "=" * 70)
print("SECTION 4: CHURN PATTERN ANALYSIS")
print("=" * 70)

churn_by_loyalty = df.groupby(['loyalty_tier', 'churn_risk_category']).size().unstack(fill_value=0)
print(f"\nChurn Risk by Loyalty Tier:")
print(churn_by_loyalty.to_string())

churn_by_engagement = df.groupby(['engagement_score', 'churn_risk_category']).size().unstack(fill_value=0)
print(f"\nChurn Risk by Engagement Score:")
print(churn_by_engagement.to_string())

churn_by_discount = df.groupby(['discount_dependency_score', 'churn_risk_category']).size().unstack(fill_value=0)
print(f"\nChurn Risk by Discount Dependency:")
print(churn_by_discount.to_string())

churn_by_return = df.groupby(['return_behavior_score', 'churn_risk_category']).size().unstack(fill_value=0)
print(f"\nChurn Risk by Return Behavior:")
print(churn_by_return.to_string())

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

churn_by_loyalty.plot(kind='bar', ax=axes[0, 0], color=[churn_colors.get(c, '#999') for c in churn_by_loyalty.columns])
axes[0, 0].set_title('Churn Risk by Loyalty Tier', fontsize=14, fontweight='bold')
axes[0, 0].set_xlabel('Loyalty Tier')
axes[0, 0].set_ylabel('Count')
axes[0, 0].legend(title='Churn Risk')

churn_by_engagement.plot(kind='bar', ax=axes[0, 1],
                         color=[churn_colors.get(c, '#999') for c in churn_by_engagement.columns])
axes[0, 1].set_title('Churn Risk by Engagement', fontsize=14, fontweight='bold')
axes[0, 1].set_xlabel('Engagement Score')
axes[0, 1].set_ylabel('Count')
axes[0, 1].legend(title='Churn Risk')

churn_by_discount.plot(kind='bar', ax=axes[1, 0],
                       color=[churn_colors.get(c, '#999') for c in churn_by_discount.columns])
axes[1, 0].set_title('Churn Risk by Discount Dependency', fontsize=14, fontweight='bold')
axes[1, 0].set_xlabel('Discount Dependency')
axes[1, 0].set_ylabel('Count')
axes[1, 0].legend(title='Churn Risk')

churn_by_return.plot(kind='bar', ax=axes[1, 1],
                     color=[churn_colors.get(c, '#999') for c in churn_by_return.columns])
axes[1, 1].set_title('Churn Risk by Return Behavior', fontsize=14, fontweight='bold')
axes[1, 1].set_xlabel('Return Behavior')
axes[1, 1].set_ylabel('Count')
axes[1, 1].legend(title='Churn Risk')

plt.tight_layout()
plt.savefig('C:\\Users\\win 10\\Desktop\\InsightFlow\\outputs\\charts\\churn_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("\n[CHART SAVED] outputs/charts/churn_analysis.png")

print("\n" + "=" * 70)
print("KEY BUSINESS INSIGHTS SUMMARY")
print("=" * 70)
print("""
1. REVENUE INSIGHTS:
   - Total revenue of ${total_revenue:,.2f} from {total_orders} orders
   - Highest revenue categories require strategic focus
   - Revenue varies significantly by region

2. CUSTOMER INSIGHTS:
   - {high_risk_pct:.1f}% of transactions are from high-risk churn customers
   - Premium customers (Platinum) show significantly higher CLV
   - Engagement score is a strong retention indicator

3. CHURN PATTERNS:
   - High discount dependency correlates with higher churn risk
   - Low engagement customers are most likely to churn
   - Return behavior is a churn warning signal

4. PRODUCT INSIGHTS:
   - Return rates vary significantly by category
   - Discount strategy needs optimization
   - Seasonal patterns show clear revenue cycles

5. RECOMMENDATION:
   - Focus retention efforts on Medium Risk customers
   - Develop loyalty programs for Discount Hunters
   - Target regional underperformance with local strategies
""".format(
    total_revenue=total_revenue,
    total_orders=total_orders,
    high_risk_pct=churn_dist.get('High Risk', 0)/len(df)*100
))

print("=" * 70)
print("EDA COMPLETE - All charts saved to outputs/charts/")
print("=" * 70)
