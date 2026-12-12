import os
import json
import requests
from dotenv import load_dotenv
from requests_oauthlib import OAuth1

load_dotenv()

store_url = os.getenv("WC_STORE_URL")

auth = OAuth1(
    os.getenv("WC_CONSUMER_KEY"),
    os.getenv("WC_CONSUMER_SECRET"),
    signature_method="HMAC-SHA1",
    signature_type="QUERY"
)

customers = []
page = 1

while True:

    response = requests.get(
        f"{store_url}/wp-json/wc/v3/customers",
        auth=auth,
        params={
            "per_page": 100,
            "page": page
        }
    )

    response.raise_for_status()

    data = response.json()

    if not data:
        break

    # Keep only our synthetic test customers
    test_customers = [
        c for c in data
        if c.get("email", "").endswith("@example.com")
    ]

    customers.extend(test_customers)

    print(f"Page {page}: {len(data)} records retrieved")

    if len(data) < 100:
        break

    page += 1

os.makedirs("data/raw", exist_ok=True)

with open("data/raw/customers.json", "w") as file:
    json.dump(customers, file, indent=4)

print("\nCustomer extraction completed!")
print("Total test customers:", len(customers))
print("Saved to data/raw/customers.json")
