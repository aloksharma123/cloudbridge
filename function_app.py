
import azure.functions as func
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)


@app.route(route="health", methods=["GET"])
def health_check(req: func.HttpRequest) -> func.HttpResponse:

    logging.info("CloudBridge health check executed.")

    return func.HttpResponse(
        "CloudBridge is running successfully!",
        status_code=200
    )
