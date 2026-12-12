import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from dotenv import load_dotenv
import os

load_dotenv()

# Safely construct the database connection
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

orders = pd.read_csv("data/processed/orders_clean.csv")
items = pd.read_csv("data/processed/order_items_clean.csv")

# Load orders first
orders.to_sql("orders", con=engine, if_exists="append", index=False)

# Load order items next
items.to_sql("order_items", con=engine, if_exists="append", index=False)

print("Orders loaded:", len(orders))
print("Order items loaded:", len(items))
print("Loading completed!")

engine.dispose()
