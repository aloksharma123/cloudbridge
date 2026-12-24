
import requests
import psycopg
import jwt
import time
import getpass

# 1. Read our private key
with open("keys/private_key.pem", "r") as file:
    private_key = file.read()

# 2. Create JWT
payload = {
    "iss": "cloudbridge-app",
    "sub": "cloudbridge-app",
    "aud": "http://localhost:5000/token",
    "iat": int(time.time()),
    "exp": int(time.time()) + 300
}

client_assertion = jwt.encode(
    payload,
    private_key,
    algorithm="RS256"
)

# 3. Request access token
token_response = requests.post(
    "http://localhost:5000/token",
    data={"client_assertion": client_assertion},
    timeout=10
)

token_response.raise_for_status()
access_token = token_response.json()["access_token"]

print("Access token received!")

# 4. Retrieve customers from protected API
headers = {
    "Authorization": f"Bearer {access_token}"
}

response = requests.get(
    "http://localhost:5000/api/customers",
    headers=headers,
    timeout=10
)

response.raise_for_status()
customers = response.json()

print("Customers retrieved:", len(customers))

# 5. Connect to PostgreSQL
password = getpass.getpass("PostgreSQL password: ")

with psycopg.connect(
    host="localhost",
    port=5432,
    dbname="company",
    user="postgres",
    password=password
) as connection:

    with connection.cursor() as cursor:

        # 6. Save customers into database
        for customer in customers:
            cursor.execute(
                """
                INSERT INTO customers (id, name, company)
                VALUES (%s, %s, %s)
                ON CONFLICT (id)
                DO UPDATE SET
                    name = EXCLUDED.name,
                    company = EXCLUDED.company;
                """,
                (
                    customer["id"],
                    customer["name"],
                    customer["company"]
                )
            )

    print("Customer data saved successfully!")
