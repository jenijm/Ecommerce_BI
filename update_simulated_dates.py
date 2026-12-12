import pandas as pd
from sqlalchemy import create_engine, text, URL
from dotenv import load_dotenv
import os

load_dotenv()

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# Read the original order data
orders = pd.read_csv("data/processed/orders_clean.csv")

# Generate reproducible simulated dates across July–December 2026
dates = pd.date_range(
    start="2026-07-01",
    end="2026-12-12",
    periods=len(orders)
)

orders["simulated_order_date"] = dates.date

# Update each order in MySQL
with engine.begin() as connection:
    for _, row in orders.iterrows():
        connection.execute(
            text("""
                UPDATE orders
                SET simulated_order_date = :simulated_date
                WHERE order_id = :order_id
            """),
            {
                "simulated_date": row["simulated_order_date"],
                "order_id": int(row["order_id"])
            }
        )

print("Simulated dates updated:", len(orders))

engine.dispose()
