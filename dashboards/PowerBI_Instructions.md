POWER BI DASHBOARD - BUILD INSTRUCTIONS
==========================================
Project: InsightFlow
Style: Corporate + Executive Premium

Color Palette (use these):
- Primary Dark: #1A1A2E
- Primary Blue: #2E86AB
- Accent Gold: #D4AF37
- Success Green: #6A994E
- Warning Orange: #F18F01
- Danger Red: #C73E1D
- Neutral Gray: #F5F5F5



PAGE 1: EXECUTIVE SUMMARY
==========================================

Visuals to add:

1. CARD: "Total Revenue"
   - Value: SUM(powerbi_orders[final_price])
   - Format: $0.0M

2. CARD: "Total Customers"
   - Value: DISTINCTCOUNT(powerbi_orders[customer_id])
   - Format: #,0

3. CARD: "Churn Rate"
   - Value: 
     CALCULATE(
       DISTINCTCOUNT(powerbi_orders[customer_id]),
       powerbi_orders[churn_risk_category] = "High Risk"
     ) / DISTINCTCOUNT(powerbi_orders[customer_id])
   - Format: 0.0%

4. CARD: "Avg Order Value"
   - Value: AVERAGE(powerbi_orders[final_price])
   - Format: $0.00

5. LINE CHART: "Monthly Revenue Trend"
   - Axis: powerbi_orders[year_month]
   - Values: SUM(powerbi_orders[final_price])
   - Format: $ (millions)
   - Color: #2E86AB
   - Add trend line

6. CLUSTERED BAR: "Revenue by Category"
   - Axis: powerbi_orders[product_category]
   - Values: SUM(powerbi_orders[final_price])
   - Color: #2E86AB

7. DONUT CHART: "Customer Churn Risk"
   - Legend: powerbi_orders[churn_risk_category]
   - Values: DISTINCTCOUNT(powerbi_orders[customer_id])
   - Colors: Low=#6A994E, Medium=#F18F01, High=#C73E1D

8. MAP or TABLE: "Revenue by Region"
   - Region: powerbi_orders[region]
   - Revenue: SUM(powerbi_orders[final_price])
   - Customer Count: DISTINCTCOUNT(powerbi_orders[customer_id])

Layout suggestion:
  Row 1: 4 Cards (Total Revenue, Customers, Churn Rate, AOV)
  Row 2: Line Chart (left, 60%) + Donut (right, 40%)
  Row 3: Category Bar (left, 50%) + Region Table (right, 50%)

Page title: "EXECUTIVE SUMMARY"
Add text box with: "InsightFlow | E-Commerce Analytics Platform"



PAGE 2: REVENUE INTELLIGENCE
==========================================

Visuals:

1. AREA CHART: "Revenue Trend"
   - Axis: powerbi_orders[order_date]
   - Values: SUM(powerbi_orders[final_price])

2. CLUSTERED COLUMN: "Quarterly Revenue"
   - Axis: powerbi_orders[year] and powerbi_orders[quarter]
   - Values: SUM(powerbi_orders[final_price])

3. PIE CHART: "Revenue by Payment Method"
   - Legend: powerbi_orders[payment_method]
   - Values: SUM(powerbi_orders[final_price])

4. TABLE: "Category Performance"
   - Columns: product_category, Revenue, Orders, Avg Order Value, Return Rate

5. SLICER: "Year" (vertical, left side)
   - Field: powerbi_orders[year]

6. LINE CHART: "Monthly Orders Trend"
   - Axis: year_month
   - Values: COUNT(powerbi_orders[order_id])

Page title: "REVENUE INTELLIGENCE"



PAGE 3: CUSTOMER ANALYTICS
==========================================

Visuals:

1. SCATTER CHART: "CLV vs Revenue by Customer"
   - Values: powerbi_customers[total_revenue] (X-axis)
   - Values: powerbi_customers[clv] (Y-axis)
   - Legend: powerbi_customers[loyalty_tier]

2. CLUSTERED BAR: "Customers by Loyalty Tier"
   - Axis: powerbi_customers[loyalty_tier]
   - Values: COUNT(powerbi_customers[customer_id])

3. GAUGE: "Average Satisfaction Score"
   - Value: AVERAGE(powerbi_orders[satisfaction_score])
   - Target: 10

4. RIBBON CHART: "Loyalty Tier Performance"
   - Legend: powerbi_customers[loyalty_tier]
   - Values: AVERAGE(powerbi_customers[clv])

5. TABLE: "Top Customers"
   - Columns: customer_id, total_revenue, total_orders, clv, loyalty_tier
   - Filter: Top N = 10 by total_revenue

6. SLICER: "Region" (dropdown)
   - Field: powerbi_orders[region]

Page title: "CUSTOMER ANALYTICS"



PAGE 4: CHURN DASHBOARD
==========================================

Visuals:

1. STACKED BAR: "Churn Risk by Loyalty Tier"
   - Axis: powerbi_orders[loyalty_tier]
   - Values: COUNT(powerbi_orders[customer_id])
   - Legend: powerbi_orders[churn_risk_category]

2. STACKED BAR: "Churn Risk by Engagement"
   - Axis: powerbi_orders[engagement_score]
   - Values: COUNT(powerbi_orders[customer_id])
   - Legend: powerbi_orders[churn_risk_category]

3. TABLE: "High Risk Customers"
   - Columns: customer_id, churn_risk_category, predicted_churn_probability,
              total_revenue, recency_days, loyalty_tier
   - Filter: churn_risk_category = "High Risk"

4. KPI CARD: "High Risk Count"
   - Value: COUNTROWS(FILTER(powerbi_orders, powerbi_orders[churn_risk_category] = "High Risk"))

5. KPI CARD: "Avg Churn Probability"
   - Value: AVERAGE(powerbi_orders[predicted_churn_probability])
   - Format: 0.0%

6. DONUT: "Churn Risk Distribution"
   - Legend: churn_risk_category
   - Values: COUNT(powerbi_orders[customer_id])

Page title: "CHURN ANALYTICS"



PAGE 5: CUSTOMER PERSONAS
==========================================

Visuals:

1. CLUSTERED BAR: "Avg Revenue by Persona"
   - Axis: powerbi_orders[purchase_frequency_score] (proxy for persona logic)
   - Values: AVERAGE(powerbi_orders[total_revenue])

2. TABLE: "Persona Strategy Summary"
   - You can create this as a manual table with:
     Persona Name | Key Behavior | Retention Strategy | Revenue Impact

3. STACKED BAR: "Persona by Loyalty Distribution"
   - Axis: powerbi_orders[loyalty_tier]
   - Stacked: powerbi_orders[churn_risk_category]

4. CARD: "Loyal Premium Customers"
   - COUNTROWS(FILTER(powerbi_customers, powerbi_customers[loyalty_tier] = "Platinum"))

5. CARD: "At-Risk Customers"
   - COUNTROWS(FILTER(powerbi_customers, powerbi_customers[churn_risk_category] = "High Risk"))

Page title: "CUSTOMER PERSONAS"



PAGE 6: RECOMMENDATIONS
==========================================

This page is text-driven.

Add text boxes with:

BOX 1 - Title: "BUSINESS RECOMMENDATIONS"

BOX 2 - Section: "1. Reduce Discount Dependency"
Text: "High discount dependency increases churn risk. Shift from discount-based to loyalty-based retention. Introduce tiered rewards (Bronze → Silver → Gold → Platinum) with non-discount benefits like early access and exclusive products."

BOX 3 - Section: "2. Target Medium Risk Customers"
Text: "2,709 customers are Medium Risk with $8.1M recoverable revenue. A 30% retention rate on this segment could save $2.44M. Launch personalized win-back campaigns with tailored offers."

BOX 4 - Section: "3. Improve Engagement"
Text: "Low engagement is the #1 churn driver. Implement personalized email campaigns, push notifications, and re-engagement sequences. Track engagement score quarterly."

BOX 5 - Section: "4. Regional Optimization"
Text: "North and Central-West regions are underperforming. Develop localized marketing strategies and region-specific promotions. Consider regional distribution partnerships."

BOX 6 - Section: "5. Premium Tier Development"
Text: "Platinum customers have 4.5x higher CLV than Bronze. Invest in VIP programs, referral rewards, and exclusive benefits to convert High Potential customers into Premium."

Page title: "RECOMMENDATIONS"

FORMATTING TIPS:
- Use dark theme background (#1A1A2E) or clean white (#FFFFFF)
- Keep fonts consistent (Segoe UI, Calibri, or similar)
- Use subtle gridlines or none
- Add company logo placeholder if desired
- Keep max 3-4 visuals per row
- Use consistent card shapes and shadows
