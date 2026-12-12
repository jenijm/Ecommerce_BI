import json
import pandas as pd
import os

# Read raw customer JSON
with open("data/raw/customers.json", "r") as file:
    customers = json.load(file)

df = pd.DataFrame(customers)

# Select required columns
df = df[[
    "id",
    "first_name",
    "last_name",
    "email",
    "billing",
    "date_created"
]].copy()

# Extract billing information
df["city"] = df["billing"].apply(
    lambda x: x.get("city", "")
)

df["state"] = df["billing"].apply(
    lambda x: x.get("state", "")
)

df["country"] = df["billing"].apply(
    lambda x: x.get("country", "")
)

df["postcode"] = df["billing"].apply(
    lambda x: x.get("postcode", "")
)

# Rename columns
df = df.rename(columns={
    "id": "customer_id"
})

# Remove nested billing column
df = df.drop(columns=["billing"])

# Convert date
df["date_created"] = pd.to_datetime(
    df["date_created"],
    errors="coerce"
)

# Handle missing values
df = df.fillna({
    "first_name": "",
    "last_name": "",
    "email": "",
    "city": "",
    "state": "",
    "country": "",
    "postcode": ""
})

# Save processed data
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/customers_clean.csv",
    index=False
)

print("Customer transformation completed!")
print("Dataset shape:", df.shape)
print(df.head())
