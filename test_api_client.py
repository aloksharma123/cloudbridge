
from api_client import get_access_token, fetch_customers

# Step 1: Get access token
token = get_access_token()

print("Access token received successfully!")

# Step 2: Fetch customers
customers = fetch_customers(token)

print("\nCustomer records:")

for customer in customers:
    print(customer)
