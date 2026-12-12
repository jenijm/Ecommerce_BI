import os
import requests
from dotenv import load_dotenv
from requests_oauthlib import OAuth1

load_dotenv()

store_url = os.getenv("WC_STORE_URL")
consumer_key = os.getenv("WC_CONSUMER_KEY")
consumer_secret = os.getenv("WC_CONSUMER_SECRET")

auth = OAuth1(
    consumer_key,
    consumer_secret,
    signature_method="HMAC-SHA1",
    signature_type="QUERY"
)

customers = [
    ("Arun", "Kumar", "Kochi", "Kerala", "682001"),
    ("Anjali", "Menon", "Thrissur", "Kerala", "680001"),
    ("Rahul", "Nair", "Kozhikode", "Kerala", "673001"),
    ("Sneha", "Reddy", "Bengaluru", "Karnataka", "560001"),
    ("Vijay", "Sharma", "Chennai", "Tamil Nadu", "600001"),
    ("Priya", "Patel", "Mumbai", "Maharashtra", "400001"),
    ("Kiran", "Das", "Kolkata", "West Bengal", "700001"),
    ("Meera", "Iyer", "Coimbatore", "Tamil Nadu", "641001"),
    ("Amit", "Verma", "Delhi", "Delhi", "110001"),
    ("Divya", "Rao", "Hyderabad", "Telangana", "500001"),
    ("Sanjay", "Pillai", "Alappuzha", "Kerala", "688001"),
    ("Neha", "Gupta", "Pune", "Maharashtra", "411001"),
    ("Manu", "Joseph", "Kottayam", "Kerala", "686001"),
    ("Pooja", "Singh", "Jaipur", "Rajasthan", "302001"),
    ("Ajay", "Thomas", "Kannur", "Kerala", "670001"),
    ("Riya", "Shah", "Ahmedabad", "Gujarat", "380001"),
    ("Nikhil", "Roy", "Kochi", "Kerala", "682002"),
    ("Asha", "Krishnan", "Bengaluru", "Karnataka", "560002"),
    ("Deepak", "Mishra", "Lucknow", "Uttar Pradesh", "226001"),
    ("Lakshmi", "Bose", "Kollam", "Kerala", "691001")
]

for i, customer in enumerate(customers, start=1):

    first_name, last_name, city, state, postcode = customer

    data = {
        "email": f"bi.test.customer{i}@example.com",
        "first_name": first_name,
        "last_name": last_name,
        "billing": {
            "first_name": first_name,
            "last_name": last_name,
            "city": city,
            "state": state,
            "country": "IN",
            "postcode": postcode,
            "email": f"bi.test.customer{i}@example.com"
        }
    }

    response = requests.post(
        f"{store_url}/wp-json/wc/v3/customers",
        auth=auth,
        json=data
    )

    if response.status_code == 201:
        result = response.json()
        print(f"Created customer: {first_name} {last_name} | ID: {result['id']}")
    else:
        print(f"Failed: {first_name} {last_name}")
        print(response.status_code, response.text)

print("Customer creation process completed!")
