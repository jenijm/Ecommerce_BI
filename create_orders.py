import os
import random
import requests
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
from requests_oauthlib import OAuth1

load_dotenv()

random.seed(42)

store_url = os.getenv("WC_STORE_URL")

auth = OAuth1(
    os.getenv("WC_CONSUMER_KEY"),
    os.getenv("WC_CONSUMER_SECRET"),
    signature_method="HMAC-SHA1",
    signature_type="QUERY"
)

# 1. Fetch existing customers
response = requests.get(
    f"{store_url}/wp-json/wc/v3/customers",
    auth=auth,
    params={"per_page": 100}
)
response.raise_for_status()

customers = [
    c for c in response.json()
    if c.get("email", "").endswith("@example.com")
]

print("Test customers found:", len(customers))

# 2. Product IDs from our WooCommerce catalogue
product_ids = [14, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]

# 3. Order statuses
statuses = [
    "completed",
    "completed",
    "processing",
    "on-hold",
    "cancelled"
]

# 4. Create 40 orders
for i in range(1, 41):

    customer = random.choice(customers)

    # Generate a date within July–December 2026
    start_date = datetime(2026, 7, 1, tzinfo=timezone.utc)
    end_date = datetime(2026, 12, 12, tzinfo=timezone.utc)

    days_range = (end_date - start_date).days
    order_date = start_date + timedelta(
        days=random.randint(0, days_range),
        hours=random.randint(8, 20)
    )

    # Select 1–3 products for each order
    selected_products = random.sample(
        product_ids,
        random.randint(1, 3)
    )

    line_items = []

    for product_id in selected_products:
        line_items.append({
            "product_id": product_id,
            "quantity": random.randint(1, 3)
        })

    status = random.choice(statuses)

    billing = customer.get("billing", {})

    order_data = {
        "customer_id": customer["id"],
        "status": status,
        "date_created": order_date.isoformat(),
        "billing": {
            "first_name": billing.get("first_name", ""),
            "last_name": billing.get("last_name", ""),
            "email": customer["email"],
            "city": billing.get("city", ""),
            "state": billing.get("state", ""),
            "country": "IN",
            "postcode": billing.get("postcode", "")
        },
        "payment_method": "cod",
        "payment_method_title": "Cash on Delivery",
        "set_paid": status in ["completed", "processing"],
        "line_items": line_items
    }

    result = requests.post(
        f"{store_url}/wp-json/wc/v3/orders",
        auth=auth,
        json=order_data
    )

    if result.status_code == 201:
        order = result.json()
        print(
            f"Order {i}: ID {order['id']} | "
            f"Customer {customer['id']} | "
            f"Status {order['status']} | "
            f"Total ₹{order['total']}"
        )
    else:
        print(f"Order {i} failed: {result.status_code}")
        print(result.text)
        break

print("Order creation process completed!")
