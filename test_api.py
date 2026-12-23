import requests

url = "https://jsonplaceholder.typicode.com/users"

try:

    response = requests.get(url, timeout=10)

    response.raise_for_status()

    users = response.json()

    for user in users:

        user_id = user["id"]
        name = user["name"]
        email = user["email"]
        company = user["company"]["name"]

        print("ID:", user_id)
        print("Name:", name)
        print("Email:", email)
        print("Company:", company)
        print("-------------------")

except requests.exceptions.Timeout:
    print("The API took too long to respond.")

except requests.exceptions.HTTPError as error:
    print("HTTP error:", error)

except requests.exceptions.RequestException as error:
    print("Network or request error:", error)

except ValueError:
    print("The API returned invalid JSON.")