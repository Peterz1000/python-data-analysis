# ============================================
# Sales Data — Exploratory Data Analysis
# Author: Edem Uyimeabasi Linus
# ============================================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data (using a sample CSV)
df = pd.read_csv('sales_data.csv', parse_dates=['order_date'])

# --- Basic overview ---
print(df.shape)
print(df.dtypes)
print(df.isnull().sum())
print(df.describe())

# --- Clean data ---
df.dropna(subset=['order_value', 'product_name'], inplace=True)
df['order_value'] = pd.to_numeric(df['order_value'], errors='coerce')
df['month'] = df['order_date'].dt.to_period('M')

# --- Monthly revenue trend ---
monthly = df.groupby('month')['order_value'].sum().reset_index()
monthly['month'] = monthly['month'].astype(str)

plt.figure(figsize=(12, 5))
plt.plot(monthly['month'], monthly['order_value'],
         marker='o', linewidth=2, color='#5B6CF6')
plt.title('Monthly Revenue Trend', fontsize=14)
plt.xlabel('Month')
plt.ylabel('Total Revenue (₦)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('monthly_revenue.png', dpi=150)
plt.show()

# --- Top 10 products ---
top_products = (df.groupby('product_name')['order_value']
                  .sum()
                  .sort_values(ascending=False)
                  .head(10))

plt.figure(figsize=(10, 6))
sns.barplot(x=top_products.values, y=top_products.index,
            palette='Blues_r')
plt.title('Top 10 Products by Revenue', fontsize=14)
plt.xlabel('Total Revenue')
plt.tight_layout()
plt.savefig('top_products.png', dpi=150)
plt.show()

# --- Revenue distribution ---
plt.figure(figsize=(8, 5))
sns.histplot(df['order_value'], bins=40, kde=True, color='#5B6CF6')
plt.title('Order Value Distribution', fontsize=14)
plt.xlabel('Order Value (₦)')
plt.tight_layout()
plt.savefig('revenue_distribution.png', dpi=150)
plt.show()

print("Analysis complete. Charts saved.")
