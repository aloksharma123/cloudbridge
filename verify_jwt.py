import jwt

# Read the public key
with open("keys/public_key.pem", "r") as file:
    public_key = file.read()

# Read the private key
with open("keys/private_key.pem", "r") as file:
    private_key = file.read()

# Generate a JWT for testing
payload = {
    "iss": "cloudbridge-app",
    "sub": "cloudbridge-app",
    "aud": "https://localhost/token"
}

token = jwt.encode(
    payload,
    private_key,
    algorithm="RS256"
)

# Verify the JWT
decoded_token = jwt.decode(
    token,
    public_key,
    algorithms=["RS256"],
    audience="https://localhost/token"
)

print("JWT signature is valid!")
print("Decoded payload:")
print(decoded_token)