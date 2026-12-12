
import os
import requests
from dotenv import load_dotenv
from requests_oauthlib import OAuth1

# Load credentials
load_dotenv()

store_url = os.getenv("WC_STORE_URL")
consumer_key = os.getenv("WC_CONSUMER_KEY")
consumer_secret = os.getenv("WC_CONSUMER_SECRET")

# Check credentials
if not all([store_url, consumer_key, consumer_secret]):
    raise ValueError("Missing API credentials in .env file")

# OAuth 1.0a authentication for HTTP
auth = OAuth1(
    consumer_key,
    consumer_secret,
    signature_method="HMAC-SHA1",
    signature_type="QUERY"
)

# WooCommerce products endpoint
url = f"{store_url}/wp-json/wc/v3/products"

try:
    response = requests.get(
        url,
        auth=auth,
        params={"per_page": 100},
        timeout=30
    )

    print("HTTP Status:", response.status_code)

    if response.status_code == 200:
        products = response.json()

        print("API Connection Successful!")
        print("Total products retrieved:", len(products))
        print("\nPRODUCT DETAILS")

        for product in products:
            print(
                product["id"],
                "|",
                product["name"],
                "| ₹",
                product["price"]
            )

    else:
        print("API connection failed.")
        print("Response:", response.text[:500])

except requests.exceptions.RequestException as error:
    print("Connection error:", error)
