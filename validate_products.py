
import pandas as pd

df = pd.read_csv("data/processed/products_clean.csv")

print("DATA QUALITY REPORT")

# 1. Missing values
print("\nMissing values:")
print(df.isnull().sum())

# 2. Duplicate product IDs
print("\nDuplicate product IDs:")
print(df["id"].duplicated().sum())

# 3. Duplicate product names
print("\nDuplicate product names:")
print(df["name"].duplicated().sum())

# 4. Invalid prices
print("\nProducts with invalid prices:")
print(df[df["price"] <= 0][["name", "price"]])

# 5. Category distribution
print("\nProducts by category:")
print(df["category"].value_counts())

# 6. Price summary
print("\nPrice summary:")
print(df["price"].describe())
