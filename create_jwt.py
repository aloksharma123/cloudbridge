import jwt
import time

# Read our private key
with open("keys/private_key.pem", "r") as file:
    private_key = file.read()

# Create JWT payload
payload = {
    "iss": "cloudbridge-app",
    "sub": "cloudbridge-app",
    "aud": "https://localhost/token",
    "iat": int(time.time()),
    "exp": int(time.time()) + 300
}

# Sign the JWT
token = jwt.encode(
    payload,
    private_key,
    algorithm="RS256"
)

print("Generated JWT:")
print(token)