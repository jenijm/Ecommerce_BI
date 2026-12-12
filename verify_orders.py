import os
import requests
from dotenv import load_dotenv
from requests_oauthlib import OAuth1

load_dotenv()

auth = OAuth1(
    os.getenv("WC_CONSUMER_KEY"),
    os.getenv("WC_CONSUMER_SECRET"),
    signature_method="HMAC-SHA1",
    signature_type="QUERY"
)

url = os.getenv("WC_STORE_URL")

response = requests.get(
    f"{url}/wp-json/wc/v3/orders",
    auth=auth,
    params={"per_page": 100}
)

response.raise_for_status()

orders = response.json()

print("Total orders retrieved:", len(orders))

for order in orders:
    if 27 <= order["id"] <= 66:
        print(
            order["id"],
            order["status"],
            order["total"],
            order["customer_id"]
        )
