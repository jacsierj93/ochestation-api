from fastapi.testclient import TestClient
from orchestration_api.main import app
import pytest

@pytest.fixture(scope="module")
def test_client():
    client = TestClient(app)
    yield client

def test_create_transaction(test_client):
    response = test_client.post(
        "/transactions",
        json={
            "value": "250.00",
            "description": "T-Shirt",
            "method": "credit_card",
            "cardNumber": "2222",
            "cardHolderName": "Simplenube Store",
            "cardExpirationDate": "04/28",
            "cardCvv": "222"
        }
    )
    assert response.status_code == 201
    assert "id" in response.json()
    assert response.json()["value"] == "250.00"
    assert response.json()["method"] == "credit_card"

def test_create_transaction_with_idempotency(test_client):
    idempotency_key = "unique-idempotency-key"
    
    # First request
    response = test_client.post(
        "/transactions",
        json={
            "value": "250.00",
            "description": "T-Shirt",
            "method": "credit_card",
            "cardNumber": "2222",
            "cardHolderName": "Simplenube Store",
            "cardExpirationDate": "04/28",
            "cardCvv": "222"
        },
        headers={"Idempotency-Key": idempotency_key}
    )
    assert response.status_code == 201

    # Second request with the same idempotency key
    response = test_client.post(
        "/transactions",
        json={
            "value": "250.00",
            "description": "T-Shirt",
            "method": "credit_card",
            "cardNumber": "2222",
            "cardHolderName": "Simplenube Store",
            "cardExpirationDate": "04/28",
            "cardCvv": "222"
        },
        headers={"Idempotency-Key": idempotency_key}
    )
    assert response.status_code == 200
    assert response.json()["value"] == "250.00"  # Ensure the same transaction is returned

def test_create_transaction_invalid_method(test_client):
    response = test_client.post(
        "/transactions",
        json={
            "value": "250.00",
            "description": "T-Shirt",
            "method": "invalid_method",
            "cardNumber": "2222",
            "cardHolderName": "Simplenube Store",
            "cardExpirationDate": "04/28",
            "cardCvv": "222"
        }
    )
    assert response.status_code == 400
    assert "detail" in response.json()  # Check for error details in response