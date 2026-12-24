
import requests
import jwt
import time


def get_access_token():

    with open("keys/private_key.pem", "r") as file:
        private_key = file.read()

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

    response = requests.post(
        "http://localhost:5000/token",
        data={"client_assertion": client_assertion},
        timeout=10
    )

    response.raise_for_status()

    access_token = response.json()["access_token"]

    return access_token


def fetch_customers(access_token):

    headers = {
        "Authorization": f"Bearer {access_token}"
    }

    response = requests.get(
        "http://localhost:5000/api/customers",
        headers=headers,
        timeout=10
    )

    response.raise_for_status()

    return response.json()
