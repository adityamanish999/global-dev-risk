import pandas as pd
import numpy as np
import sqlite3
import os

# Load dataset
df = pd.read_excel(r'..\Country_data.xlsx')

print(f"Initial shape: {df.shape}")

# 1. Check missing & duplicates
df.drop_duplicates(inplace=True)
df.dropna(inplace=True)
print(f"Shape after dropna/duplicates: {df.shape}")

# 2. Handle outliers & extreme inflation
def cap_outliers(series, lower_quantile=0.05, upper_quantile=0.95):
    lower_bound = series.quantile(lower_quantile)
    upper_bound = series.quantile(upper_quantile)
    return np.clip(series, lower_bound, upper_bound)

for col in ['income', 'gdpp', 'child_mort']:
    df[col] = cap_outliers(df[col])

# For inflation, handle negative values (set to 0) and extreme upper
df['inflation'] = df['inflation'].apply(lambda x: max(0, x))
df['inflation'] = cap_outliers(df['inflation'], 0.0, 0.95)

# 3. Derived Features
df['Development_Index'] = (df['income'] + df['gdpp'] + df['life_expec']) / df['child_mort']
df['Trade_Balance'] = df['exports'] - df['imports']
df['Health_Impact_Ratio'] = df['health'] / df['child_mort']

# 4. Rule-Based Segmentation
conditions = [
    (df['child_mort'] > 80) & (df['income'] < 5000),
    (df['health'] < 5) & (df['child_mort'] > 70),
    (df['inflation'] > 15),
    (df['gdpp'] < 2000),
    (df['income'] > 30000) & (df['life_expec'] > 78),
    (df['income'].between(8000, 30000))
]
choices = [
    'High Risk Country',
    'Health Critical',
    'High Inflation Risk',
    'Low GDP Trap',
    'Developed Nation',
    'Emerging Economy'
]
df['segment'] = np.select(conditions, choices, default='Other')

# Descriptive stats
print(df['segment'].value_counts())

# Save clean CSV
clean_csv_path = r'..\data\clean_country_data.csv'
df.to_csv(clean_csv_path, index=False)
print(f"Cleaned dataset saved to {clean_csv_path}")

# Export to SQLite
db_path = r'..\data\database.sqlite'
# Need to make sure directory exists
if not os.path.exists(os.path.dirname(db_path)):
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    
conn = sqlite3.connect(db_path)
df.to_sql('country_stats', conn, if_exists='replace', index=False)
conn.close()

print(f"Exported to SQLite database at {db_path}")
