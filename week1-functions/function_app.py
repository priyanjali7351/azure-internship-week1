import azure.functions as func
import logging
import json
import os

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

# -- Health Check --
@app.route(route="health")
async def health_check(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Health check called")
    return func.HttpResponse(
        body=json.dumps({"status": "running"}),
        status_code=200,
        mimetype="application/json"
    )

# -- Calculator --
@app.route(route="calculate")
async def calculate(req: func.HttpRequest) -> func.HttpResponse:
    x_str = req.params.get("x")
    y_str = req.params.get("y")

    if x_str is None or y_str is None:
        return func.HttpResponse(
            body=json.dumps({"error": "Please provide x and y"}),
            status_code=400,
            mimetype="application/json"
        )

    x = float(x_str)
    y = float(y_str)

    return func.HttpResponse(
        body=json.dumps({"x": x, "y": y, "sum": x + y}),
        status_code=200,
        mimetype="application/json"
    )

# -- Secret Demo --
def get_secret(secret_name: str) -> str:
    from azure.identity import DefaultAzureCredential
    from azure.keyvault.secrets import SecretClient
    vault_url = os.environ.get("KEY_VAULT_URL")
    credential = DefaultAzureCredential()
    client = SecretClient(vault_url=vault_url, credential=credential)
    secret = client.get_secret(secret_name)
    return secret.value

@app.route(route="secret-demo")
async def secret_demo(req: func.HttpRequest) -> func.HttpResponse:
    try:
        openai_key = get_secret("openai-api-key")
        return func.HttpResponse(
            body=json.dumps({
                "message": "Secret retrieved successfully!",
                "key_length": len(openai_key)
            }),
            status_code=200,
            mimetype="application/json"
        )
    except Exception as e:
        logging.error(f"Failed to get secret: {e}")
        return func.HttpResponse(
            body=json.dumps({"error": "Could not retrieve secret"}),
            status_code=500,
            mimetype="application/json"
        )