
from transform import transform_customers

customers = [
    {"id": 1, "name": " Rahul ", "company": " ABC Ltd "},
    {"id": 2, "name": "", "company": "XYZ Ltd"},
    {"id": 3, "name": "Amit", "company": "PQR Ltd"},
    {"id": "four", "name": "John", "company": "DEF Ltd"},
    "invalid record"
]

clean, rejected = transform_customers(customers)

print("Accepted customers:")
print(clean)

print("\nRejected customers:")
print(rejected)

print("\nTotal received:", len(customers))
print("Accepted:", len(clean))
print("Rejected:", len(rejected))
