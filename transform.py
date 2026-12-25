
def transform_customers(customers):

    clean_customers = []
    rejected_customers = []

    for customer in customers:

        if not isinstance(customer, dict):
            rejected_customers.append({
                "record": customer,
                "reason": "Record is not a dictionary"
            })
            continue

        customer_id = customer.get("id")
        name = customer.get("name")
        company = customer.get("company")

        if not isinstance(customer_id, int) or isinstance(customer_id, bool):
            rejected_customers.append({
                "record": customer,
                "reason": "Invalid customer ID"
            })
            continue

        if not isinstance(name, str) or not name.strip():
            rejected_customers.append({
                "record": customer,
                "reason": "Invalid customer name"
            })
            continue

        if not isinstance(company, str) or not company.strip():
            rejected_customers.append({
                "record": customer,
                "reason": "Invalid company name"
            })
            continue

        clean_customer = {
            "id": customer_id,
            "name": name.strip(),
            "company": company.strip()
        }

        clean_customers.append(clean_customer)

    return clean_customers, rejected_customers
