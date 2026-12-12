
import json
import pandas as pd
import html

# Step 1: Read raw JSON data
with open("data/raw/products.json", "r", encoding="utf-8") as file:
    products = json.load(file)

# Step 2: Convert JSON into DataFrame
df = pd.DataFrame(products)

# Step 3: Select useful business columns
df = df[
    [
        "id",
        "name",
        "price",
        "regular_price",
        "sale_price",
        "categories",
        "stock_status",
        "total_sales",
        "date_created",
        "status"
    ]
].copy()

# Step 4: Extract category name
df["category"] = df["categories"].apply(
    lambda x: html.unescape(x[0]["name"]) if x else "Uncategorized"
)

# Step 5: Convert prices into numeric values
price_columns = ["price", "regular_price", "sale_price"]

for col in price_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Step 6: Convert product creation date
df["date_created"] = pd.to_datetime(df["date_created"])

# Step 7: Remove original nested categories column
df.drop(columns=["categories"], inplace=True)

# Step 8: Display transformed data
print("\nCLEAN PRODUCT DATA")
print(df.to_string(index=False))

print("\nDATA TYPES")
print(df.dtypes)

print("\nDATASET SHAPE")
print(df.shape)

# Step 9: Save processed data
df.to_csv("data/processed/products_clean.csv", index=False)

print("\nClean product data saved successfully!")
