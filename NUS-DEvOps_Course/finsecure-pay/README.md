# FinSecure Pay — Task 1

Python/FastAPI transaction validation API built with pytest.

## Endpoints

- `GET /health` — service health
- `POST /validate` — validate a transaction

Example:

```bash
curl -X POST http://localhost:8080/validate \
  -H 'Content-Type: application/json' \
  -d '{"transactionId":"TXN-001","sourceAccount":"ACC-1001","destinationAccount":"ACC-2002","amount":"125.50","currency":"USD"}'
```

## Validation rules

Transaction ID, source account, destination account, positive amount, and supported currency (`USD`, `EUR`, `GBP`, `SGD`) are required. Source and destination accounts must differ.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest
uvicorn app:app --host 0.0.0.0 --port 8080
```
