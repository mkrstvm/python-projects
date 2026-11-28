import os

from fastapi import FastAPI
from pydantic import BaseModel
from decimal import Decimal

SERVICE_NAME = os.getenv("SERVICE_NAME", "FinSecure Pay")

app = FastAPI(title=SERVICE_NAME, version="1.0.0")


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

    return ValidationResult(
        valid=not errors,
        transactionId=transaction.transactionId,
        errors=errors,
    )
