import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

load_dotenv()

connection_url = URL.create(
    "mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# Read cleaned product data
df = pd.read_csv("data/processed/products_clean.csv")

# Rename columns to match MySQL table
df = df.rename(columns={
    "id": "product_id",
    "name": "product_name",
    "price": "current_price",
    "status": "product_status"
})

# Select columns in MySQL table order
df = df[[
    "product_id",
    "product_name",
    "current_price",
    "regular_price",
    "sale_price",
    "category",
    "stock_status",
    "total_sales",
    "date_created",
    "product_status"
]]

# Load data into MySQL
df.to_sql(
    name="products",
    con=engine,
    if_exists="append",
    index=False
)

print("Products loaded successfully!")
print("Total products inserted:", len(df))
