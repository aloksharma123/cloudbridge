
import psycopg
import os


def get_connection():

    password = os.getenv("DB_PASSWORD")

    if not password:
        raise RuntimeError("DB_PASSWORD is not configured.")

    connection = psycopg.connect(
        host="localhost",
        port=5432,
        dbname="company",
        user="postgres",
        password=password
    )

    return connection


def save_customers(customers):

    with get_connection() as connection:

        with connection.cursor() as cursor:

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
