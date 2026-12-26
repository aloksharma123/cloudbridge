
import azure.functions as func
import logging
import json

from api_client import get_access_token, fetch_customers
from database import save_customers, save_rejections
from transform import transform_customers

app = func.FunctionApp(
    http_auth_level=func.AuthLevel.ANONYMOUS
)


@app.route(route="health", methods=["GET"])
def health_check(req: func.HttpRequest) -> func.HttpResponse:

    logging.info("CloudBridge health check executed.")

    return func.HttpResponse(
        "CloudBridge is running successfully!",
        status_code=200
    )


@app.route(route="sync", methods=["POST"])
def sync_customers(req: func.HttpRequest) -> func.HttpResponse:

    try:
        logging.info("CloudBridge synchronization started.")

        # Step 1: Authenticate
        token = get_access_token()

        # Step 2: Fetch customer data
        customers = fetch_customers(token)

        # Step 3: Transform and validate data
        clean_customers, rejected_customers = transform_customers(customers)

        # Step 4: Save clean data in PostgreSQL
        save_customers(clean_customers)

        # Step 5: Save rejected records in PostgreSQL
        save_rejections(rejected_customers)

        logging.info("CloudBridge synchronization completed.")

        result = {
            "status": "success",
            "total_received": len(customers),
            "accepted": len(clean_customers),
            "rejected": len(rejected_customers),
            "customers_synced": len(clean_customers),
            "message": "Customer synchronization completed."
        }

        return func.HttpResponse(
            json.dumps(result),
            status_code=200,
            mimetype="application/json"
        )

    except Exception:
        logging.exception("CloudBridge synchronization failed.")

        result = {
            "status": "error",
            "message": "Customer synchronization failed."
        }

        return func.HttpResponse(
            json.dumps(result),
            status_code=500,
            mimetype="application/json"
        )
