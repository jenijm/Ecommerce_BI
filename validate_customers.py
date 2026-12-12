import pandas as pd

df = pd.read_csv("data/processed/customers_clean.csv")

print("Dataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate customer IDs:")
print(df["customer_id"].duplicated().sum())

print("\nDuplicate emails:")
print(df["email"].duplicated().sum())

print("\nCustomers by city:")
print(df["city"].value_counts())

print("\nCustomer data validation completed!")
