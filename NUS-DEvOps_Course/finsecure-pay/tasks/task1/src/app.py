import os
import time

from fastapi import FastAPI, Request
from fastapi.responses import Response
from pydantic import BaseModel
from decimal import Decimal
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

SERVICE_NAME = os.getenv("SERVICE_NAME", "FinSecure Pay")

app = FastAPI(title=SERVICE_NAME, version="1.0.0")

REQUEST_COUNT = Counter(
    "finsecure_requests_total",
    "Total HTTP requests",
    ["method", "endpoint", "status"],
)
REQUEST_LATENCY = Histogram(
    "finsecure_request_duration_seconds",
    "HTTP request latency in seconds",
    ["method", "endpoint"],
)
VALIDATION_COUNT = Counter(
    "finsecure_validation_total",
    "Transaction validation outcomes",
    ["result"],
)


@app.middleware("http")
async def record_metrics(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start
    route = getattr(request.scope.get("route"), "path", request.url.path)
    REQUEST_COUNT.labels(request.method, route, str(response.status_code)).inc()
    REQUEST_LATENCY.labels(request.method, route).observe(duration)
    return response


class Transaction(BaseModel):
    transactionId: str
    sourceAccount: str
    destinationAccount: str
    amount: Decimal
    currency: str


class ValidationResult(BaseModel):
    valid: bool
    transactionId: str | None
    errors: list[str]


SUPPORTED_CURRENCIES = {"USD", "EUR", "GBP", "SGD"}


@app.get("/health")
def health():
    return {"status": "UP", "service": SERVICE_NAME}


@app.post("/validate", response_model=ValidationResult)
def validate(transaction: Transaction):
    errors: list[str] = []

    if not transaction.transactionId.strip():
        errors.append("Transaction ID is required")
    if not transaction.sourceAccount.strip():
        errors.append("Source account is required")
    if not transaction.destinationAccount.strip():
        errors.append("Destination account is required")
    if transaction.sourceAccount == transaction.destinationAccount:
        errors.append("Source and destination accounts must differ")
    if transaction.amount <= 0:
        errors.append("Amount must be greater than zero")
    if transaction.currency.upper() not in SUPPORTED_CURRENCIES:
        errors.append("Unsupported currency")

    is_valid = not errors
    VALIDATION_COUNT.labels("success" if is_valid else "failure").inc()

    return ValidationResult(
        valid=is_valid,
        transactionId=transaction.transactionId,
        errors=errors,
    )


@app.get("/metrics")
def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)
