import requests
import jwt
import time

# Step 1: Read private key
with open("keys/private_key.pem", "r") as file:
    private_key = file.read()

# Step 2: Create JWT payload
payload = {
    "iss": "cloudbridge-app",
    "sub": "cloudbridge-app",
    "aud": "http://localhost:5000/token",
    "iat": int(time.time()),
    "exp": int(time.time()) + 300
}

# Step 3: Sign JWT
client_assertion = jwt.encode(
    payload,
    private_key,
    algorithm="RS256"
)

# Step 4: Request access token
token_url = "http://localhost:5000/token"

token_response = requests.post(
    token_url,
    data={"client_assertion": client_assertion},
    timeout=10
)

token_response.raise_for_status()

token_data = token_response.json()
access_token = token_data["access_token"]

print("Access token received successfully!")

# Step 5: Request customer data
api_url = "http://localhost:5000/api/customers"

headers = {
    "Authorization": f"Bearer {access_token}"
}

customer_response = requests.get(
    api_url,
    headers=headers,
    timeout=10
)

customer_response.raise_for_status()

customers = customer_response.json()

print("\nCustomer Data:")

for customer in customers:
    print(customer)