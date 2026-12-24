from flask import Flask, request, jsonify
import jwt
import secrets

app = Flask(__name__)

# Read the public key
with open("keys/public_key.pem", "r") as file:
    public_key = file.read()

# Store issued access tokens (for this demonstration only)
valid_access_tokens = set()


@app.route("/token", methods=["POST"])
def generate_access_token():

    # Receive the signed JWT from CloudBridge
    client_assertion = request.form.get("client_assertion")

    if not client_assertion:
        return jsonify({"error": "Missing JWT"}), 400

    try:

        # Verify the JWT using the public key
        decoded = jwt.decode(
            client_assertion,
            public_key,
            algorithms=["RS256"],
            audience="http://localhost:5000/token"
        )

        # Check the application identity
        if decoded["iss"] != "cloudbridge-app":
            return jsonify({"error": "Invalid issuer"}), 401

        if decoded["sub"] != "cloudbridge-app":
            return jsonify({"error": "Invalid subject"}), 401

        # Generate an access token
        access_token = secrets.token_urlsafe(32)

        valid_access_tokens.add(access_token)

        return jsonify({
            "access_token": access_token,
            "token_type": "Bearer",
            "expires_in": 3600
        })

    except jwt.InvalidTokenError:
        return jsonify({"error": "Invalid JWT"}), 401


@app.route("/api/customers", methods=["GET"])
def get_customers():

    # Read the Authorization header
    auth_header = request.headers.get("Authorization", "")

    if not auth_header.startswith("Bearer "):
        return jsonify({"error": "Missing bearer token"}), 401

    access_token = auth_header.split(" ", 1)[1]

    if access_token not in valid_access_tokens:
        return jsonify({"error": "Invalid access token"}), 401

    # Return sample customer data
    customers = [
        {"id": 1, "name": "Rahul", "company": "ABC Ltd"},
        {"id": 2, "name": "Priya", "company": "XYZ Ltd"},
        {"id": 3, "name": "Amit", "company": "PQR Ltd"}
    ]

    return jsonify(customers)


if __name__ == "__main__":
    app.run(port=5000, debug=False)