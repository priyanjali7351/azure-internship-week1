import azure.functions as func
import logging
import json

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

# ── Health Check Function ──
@app.route(route="health")
async def health_check(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Health check endpoint called")
    
    response_body = {
        "status": "running",
        "message": "Azure Function is healthy!"
    }
    
    return func.HttpResponse(
        body=json.dumps(response_body),
        status_code=200,
        mimetype="application/json"
    )

# ── Calculator Function ──
# URL: GET /api/calculate?x=10&y=20
@app.route(route="calculate")
async def calculate(req: func.HttpRequest) -> func.HttpResponse:
    logging.info("Calculate endpoint called")
    
    # Get query parameters from URL
    x_str = req.params.get("x")
    y_str = req.params.get("y")
    
    # Validate inputs
    if x_str is None or y_str is None:
        return func.HttpResponse(
            body=json.dumps({"error": "Please provide x and y as query parameters"}),
            status_code=400,
            mimetype="application/json"
        )
    
    try:
        x = float(x_str)
        y = float(y_str)
    except ValueError:
        return func.HttpResponse(
            body=json.dumps({"error": "x and y must be numbers"}),
            status_code=400,
            mimetype="application/json"
        )
    
    result = {
        "x": x,
        "y": y,
        "sum": x + y,
        "difference": x - y,
        "product": x * y,
        "quotient": x / y if y != 0 else None
    }
    
    return func.HttpResponse(
        body=json.dumps(result),
        status_code=200,
        mimetype="application/json"
    )