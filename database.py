
import psycopg
import getpass

password = getpass.getpass("Enter your PostgreSQL password: ")

try:
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="company",
        user="postgres",
        password=password
    ) as connection:

        with connection.cursor() as cursor:
            cursor.execute("SELECT current_database();")
            database_name = cursor.fetchone()[0]

            print("Connected to PostgreSQL successfully!")
            print("Database:", database_name)

except psycopg.OperationalError as error:
    print("Database connection failed:")
    print(error)
