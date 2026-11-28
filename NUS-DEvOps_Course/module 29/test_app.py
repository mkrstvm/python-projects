from decimal import Decimal
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


def valid_transaction():
    return {
        "transactionId": "TXN-001",
        "sourceAccount": "ACC-1001",
        "destinationAccount": "ACC-2002",
        "amount": "125.50",
        "currency": "USD",
    }


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "UP", "service": "FinSecure Pay"}


def test_accepts_valid_transaction():
    response = client.post("/validate", json=valid_transaction())

    assert response.status_code == 200
    assert response.json()["valid"] is True
    assert response.json()["errors"] == []


def test_rejects_negative_amount():
    transaction = valid_transaction()
    transaction["amount"] = "-10.00"

    response = client.post("/validate", json=transaction)

    assert response.status_code == 200
    assert response.json()["valid"] is False
    assert "Amount must be greater than zero" in response.json()["errors"]


def test_rejects_same_accounts():
    transaction = valid_transaction()
    transaction["destinationAccount"] = transaction["sourceAccount"]

    response = client.post("/validate", json=transaction)

    assert response.status_code == 200
    assert response.json()["valid"] is False
    assert "Source and destination accounts must differ" in response.json()["errors"]


def test_rejects_unsupported_currency():
    transaction = valid_transaction()
    transaction["currency"] = "JPY"

    response = client.post("/validate", json=transaction)

    assert response.status_code == 200
    assert response.json()["valid"] is False
    assert "Unsupported currency" in response.json()["errors"]
