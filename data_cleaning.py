import pandas as pd

# Load dataset
df = pd.read_csv("sales_data_sample.csv",encoding="latin1")

# View first rows
print("First 5 Rows:")
print(df.head())

# Check dataset structure
print("\nDataset Info:")
print(df.info())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Convert ORDERDATE to proper datetime format
df['ORDERDATE'] = pd.to_datetime(df['ORDERDATE'])

# Create Revenue column (important business metric)
df['REVENUE'] = df['QUANTITYORDERED'] * df['PRICEEACH']

print("\nTransformed Data Preview:")
print(df[['ORDERDATE', 'PRODUCTLINE', 'QUANTITYORDERED', 'PRICEEACH', 'REVENUE']].head())

#Save cleaned dataset for SQL and PowerBI usage
df.to_csv("clean_sales_data.csv",index=False)
print("\nClean data exported successfully!")
