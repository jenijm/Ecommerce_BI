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

# Read cleaned customer data
df = pd.read_csv("data/processed/customers_clean.csv")

# Convert date column
df["date_created"] = pd.to_datetime(df["date_created"])

# Load into MySQL
df.to_sql(
    name="customers",
    con=engine,
    if_exists="append",
    index=False
)

print("Customers loaded successfully!")
print("Total customers inserted:", len(df))
