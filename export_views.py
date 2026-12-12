
import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

load_dotenv()

connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

views = {
    "monthly_sales": "SELECT * FROM vw_monthly_sales ORDER BY order_month",
    "product_performance": "SELECT * FROM vw_product_performance ORDER BY total_revenue DESC",
    "customer_analytics": "SELECT * FROM vw_customer_analytics ORDER BY total_spent DESC",
    "paid_order_details": "SELECT * FROM vw_paid_order_details ORDER BY simulated_order_date"
}

os.makedirs("data/powerbi", exist_ok=True)

for filename, query in views.items():
    df = pd.read_sql(query, engine)

    output_path = f"data/powerbi/{filename}.csv"
    df.to_csv(output_path, index=False)

    print(f"{filename}.csv exported: {len(df)} rows")

engine.dispose()

print("\nAll four Power BI datasets exported successfully!")
