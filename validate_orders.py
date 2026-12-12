import pandas as pd

orders = pd.read_csv("data/processed/orders_clean.csv")
items = pd.read_csv("data/processed/order_items_clean.csv")
customers = pd.read_csv("data/processed/customers_clean.csv")
products = pd.read_csv("data/processed/products_clean.csv")

print("ORDERS VALIDATION")
print("-----------------")

print("Orders:", len(orders))
print("Duplicate order IDs:", orders["order_id"].duplicated().sum())
print("Missing values:")
print(orders.isnull().sum())

print("\nORDER ITEMS VALIDATION")
print("---------------------")

print("Order items:", len(items))
print("Duplicate item IDs:", items["order_item_id"].duplicated().sum())

print("\nRELATIONSHIP VALIDATION")
print("----------------------")

print("Orders with unknown customers:",
      (~orders["customer_id"].isin(customers["customer_id"])).sum())

print("Items with unknown orders:",
      (~items["order_id"].isin(orders["order_id"])).sum())

print("Items with unknown products:",
      (~items["product_id"].isin(products["id"])).sum())

print("\nORDER DATE RANGE")
print("----------------")

orders["date_created"] = pd.to_datetime(orders["date_created"])

print("Earliest:", orders["date_created"].min())
print("Latest:", orders["date_created"].max())

print("\nOrders by month:")
print(orders["date_created"].dt.to_period("M").value_counts().sort_index())

print("\nValidation completed!")
