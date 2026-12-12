import json
import pandas as pd
import os

# Read raw order data
with open("data/raw/orders.json", "r") as file:
    orders = json.load(file)

orders_data = []
items_data = []

for order in orders:

    # Keep only our generated test orders
    if not (27 <= order["id"] <= 66):
        continue

    # Extract order information
    orders_data.append({
        "order_id": order["id"],
        "customer_id": order["customer_id"],
        "order_status": order["status"],
        "order_total": order["total"],
        "currency": order["currency"],
        "date_created": order["date_created"],
        "payment_method": order["payment_method"],
        "city": order["billing"].get("city", ""),
        "state": order["billing"].get("state", ""),
        "country": order["billing"].get("country", "")
    })

    # Extract individual products
    for item in order["line_items"]:

        items_data.append({
            "order_item_id": item["id"],
            "order_id": order["id"],
            "product_id": item["product_id"],
            "product_name": item["name"],
            "quantity": item["quantity"],
            "subtotal": item["subtotal"],
            "total": item["total"]
        })

# Create DataFrames
orders_df = pd.DataFrame(orders_data)
items_df = pd.DataFrame(items_data)

# Convert date
orders_df["date_created"] = pd.to_datetime(
    orders_df["date_created"]
)

# Convert numeric columns
orders_df["order_total"] = pd.to_numeric(
    orders_df["order_total"]
)

items_df["quantity"] = pd.to_numeric(
    items_df["quantity"]
)

items_df["subtotal"] = pd.to_numeric(
    items_df["subtotal"]
)

items_df["total"] = pd.to_numeric(
    items_df["total"]
)

# Save processed files
os.makedirs("data/processed", exist_ok=True)

orders_df.to_csv(
    "data/processed/orders_clean.csv",
    index=False
)

items_df.to_csv(
    "data/processed/order_items_clean.csv",
    index=False
)

print("Order transformation completed!")

print("\nOrders dataset:")
print("Shape:", orders_df.shape)
print(orders_df.head())

print("\nOrder items dataset:")
print("Shape:", items_df.shape)
print(items_df.head())
