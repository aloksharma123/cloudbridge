import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=20)

if response.status_code == 200:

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

else:
    print("API request failed:", response.status_code)