
from api_client import get_access_token, fetch_customers
from database import save_customers


def main():

    print("Starting CloudBridge...")

    # Get authentication token
    token = get_access_token()

    print("Authentication successful!")

    # Retrieve customer records
    customers = fetch_customers(token)

    print("Customers retrieved:", len(customers))

    # Save records into PostgreSQL
    save_customers(customers)

    print("CloudBridge execution completed!")


if __name__ == "__main__":
    main()
