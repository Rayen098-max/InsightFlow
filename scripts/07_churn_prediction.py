import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder
import warnings
warnings.filterwarnings('ignore')

# ── LOAD DATA ──────────────────────────────────────────────
df = pd.read_csv(r'C:\Users\win 10\Desktop\InsightFlow\data\processed\insightflow_master.csv')

# ── PREPARE FEATURES ───────────────────────────────────────
# Use one row per customer
customers = df.drop_duplicates(subset='customer_id').copy()

# Target variable — convert churn risk to binary
# High Risk = 1 (will churn), Low/Medium Risk = 0 (will not churn)
customers['churn_label'] = (customers['churn_risk_category'] == 'High Risk').astype(int)

# Features to use for prediction
features = [
    'total_revenue',
    'total_orders',
    'avg_order_value',
    'recency_days',
    'clv',
    'satisfaction_score',
    'predicted_churn_probability'
]

# Encode categorical columns
le = LabelEncoder()
customers['loyalty_tier_encoded'] = le.fit_transform(customers['loyalty_tier'])
customers['engagement_encoded'] = le.fit_transform(customers['engagement_score'])

features += ['loyalty_tier_encoded', 'engagement_encoded']

X = customers[features]
y = customers['churn_label']

# ── TRAIN MODEL ────────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# ── EVALUATE MODEL ─────────────────────────────────────────
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print("=" * 50)
print("INSIGHTFLOW — CHURN PREDICTION MODEL")
print("=" * 50)
print(f"\nModel Accuracy: {accuracy * 100:.2f}%")
print("\nDetailed Report:")
print(classification_report(y_test, y_pred, target_names=['Not Churn', 'Churn']))

# ── FEATURE IMPORTANCE ─────────────────────────────────────
print("\nTop Churn Drivers:")
importance = pd.DataFrame({
    'Feature': features,
    'Importance': abs(model.coef_[0])
}).sort_values('Importance', ascending=False)

for _, row in importance.iterrows():
    print(f"  {row['Feature']}: {row['Importance']:.4f}")

# ── SAVE PREDICTIONS ───────────────────────────────────────
customers['ml_churn_prediction'] = model.predict(customers[features])
customers['ml_churn_probability'] = model.predict_proba(customers[features])[:, 1]

output = customers[['customer_id', 'churn_risk_category', 'ml_churn_prediction', 'ml_churn_probability']]
output.to_csv(r'C:\Users\win 10\Desktop\InsightFlow\outputs\reports\churn_predictions.csv', index=False)

print("\nPredictions saved to outputs/reports/churn_predictions.csv")
print("\nDone.")