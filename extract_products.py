
import os
import json
import requests
from pathlib import Path
from dotenv import load_dotenv
from requests_oauthlib import OAuth1

# Load API credentials
load_dotenv()

store_url = os.getenv("WC_STORE_URL")
consumer_key = os.getenv("WC_CONSUMER_KEY")
consumer_secret = os.getenv("WC_CONSUMER_SECRET")

# OAuth authentication
auth = OAuth1(
    consumer_key,
    consumer_secret,
    signature_method="HMAC-SHA1",
    signature_type="QUERY"
)

url = f"{store_url}/wp-json/wc/v3/products"

# Extract all products using pagination
all_products = []
page = 1
per_page = 100

while True:
    response = requests.get(
        url,
        auth=auth,
        params={
            "per_page": per_page,
            "page": page
        },
        timeout=30
    )

    response.raise_for_status()

    products = response.json()

    if not products:
        break

    all_products.extend(products)

    print(f"Page {page}: {len(products)} products retrieved")

    if len(products) < per_page:
        break

    page += 1

# Save original API response
output_path = Path("data/raw/products.json")
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(all_products, file, indent=4, ensure_ascii=False)

print("\nProduct extraction completed!")
print("Total products:", len(all_products))
print("Saved to:", output_path)
