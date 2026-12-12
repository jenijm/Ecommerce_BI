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

orders = []
page = 1

while True:

    response = requests.get(
        f"{store_url}/wp-json/wc/v3/orders",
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

    orders.extend(data)

    print(f"Page {page}: {len(data)} orders retrieved")

    if len(data) < 100:
        break

    page += 1

# Save raw order data
os.makedirs("data/raw", exist_ok=True)

with open("data/raw/orders.json", "w") as file:
    json.dump(orders, file, indent=4)

print("\nOrder extraction completed!")
print("Total orders:", len(orders))
print("Saved to data/raw/orders.json")
