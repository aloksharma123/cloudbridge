
from psycopg.types.json import Jsonb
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

    def save_rejections(rejected_customers):

    if not rejected_customers:
        print("No rejected records to save.")
        return

    with get_connection() as connection:
        with connection.cursor() as cursor:

            for rejection in rejected_customers:

                cursor.execute(
                    """
                    INSERT INTO customer_rejections
                    (customer_record, rejection_reason)
                    VALUES (%s, %s);
                    """,
                    (
                        Jsonb(rejection["record"]),
                        rejection["reason"]
                    )
                )

    print("Rejected records saved successfully!")
