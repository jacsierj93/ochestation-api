from typing import Any, Dict, Optional, List
from orchestration_api.domain.repositories.transaction_repository import TransactionRepository
from orchestration_api.domain.entities.transaction import Transaction
from orchestration_api.domain.value_objects.card_expiration_date import CardExpirationDate
from ..http.json_server_client import JsonServerClient

class JsonServerTransactionRepository(TransactionRepository):
    def __init__(self, client: JsonServerClient):
        self.client = client

    def add(self, transaction: Transaction) -> None:
        transaction_data = {
            "id": transaction.id,
            "value": transaction.value,
            "description": transaction.description,
            "method": transaction.method,
            "cardNumber": transaction.card_number,
            "cardHolderName": transaction.card_holder_name,
            "cardExpirationDate": str(transaction.card_expiration_date),
            "cardCvv": transaction.card_cvv
        }
        self.client.create_transaction(transaction_data)

    def get(self, transaction_id: str) -> Transaction:
        try:
            transaction_data = self.client.get_transaction(transaction_id)
            if transaction_data:
                return Transaction(**transaction_data)
            return None
        except Exception:
            return None

    def list(self) -> List[Transaction]:
        transactions_data = self.client.get_transactions()
        transactions = []
        for transaction_data in transactions_data:
            transactions.append(
                Transaction(
                    id=transaction_data["id"],
                    value=transaction_data["value"],
                    description=transaction_data["description"],
                    method=transaction_data["method"],
                    card_number=transaction_data["cardNumber"] if transaction_data["cardNumber"] else "",
                    card_holder_name=transaction_data["cardHolderName"],
                    card_expiration_date=CardExpirationDate(transaction_data["cardExpirationDate"]),
                    card_cvv=transaction_data["cardCvv"]
                )
            )
        return transactions

    def delete(self, transaction_id: str) -> None:
        self.client.delete_transaction(transaction_id)