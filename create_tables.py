import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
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

tables = [

"""
CREATE TABLE IF NOT EXISTS customers (
    customer_id BIGINT PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    email VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(10),
    postcode VARCHAR(20),
    date_created DATETIME
)
""",

"""
CREATE TABLE IF NOT EXISTS orders (
    order_id BIGINT PRIMARY KEY,
    customer_id BIGINT NOT NULL,
    order_status VARCHAR(30),
    order_total DECIMAL(12,2),
    currency VARCHAR(10),
    date_created DATETIME,
    payment_method VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(10),
    FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
)
""",

"""
CREATE TABLE IF NOT EXISTS order_items (
    order_item_id BIGINT PRIMARY KEY,
    order_id BIGINT NOT NULL,
    product_id INT NOT NULL,
    product_name VARCHAR(255),
    quantity INT,
    subtotal DECIMAL(12,2),
    total DECIMAL(12,2),
    FOREIGN KEY (order_id)
        REFERENCES orders(order_id),
    FOREIGN KEY (product_id)
        REFERENCES products(product_id)
)
"""
]

with engine.begin() as conn:
    for table_sql in tables:
        conn.execute(text(table_sql))

print("Customers, orders and order_items tables created successfully!")
