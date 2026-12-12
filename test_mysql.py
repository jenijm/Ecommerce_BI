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

with engine.connect() as conn:
    result = conn.execute(
        text("SELECT DATABASE(), CURRENT_USER()")
    )
    print("MySQL connection successful!")
    print(result.fetchone())
