from typing import Any, Dict
import requests

class JsonServerClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    def get_transactions(self) -> Any:
        response = requests.get(f"{self.base_url}/transactions")
        response.raise_for_status()
        return response.json()

    def get_transaction(self, transaction_id: str) -> Any:
        response = requests.get(f"{self.base_url}/transactions/{transaction_id}")
        response.raise_for_status()
        return response.json()

    def create_transaction(self, transaction_data: Dict[str, Any]) -> Any:
        response = requests.post(f"{self.base_url}/transactions", json=transaction_data)
        response.raise_for_status()
        return response.json()

    def delete_transaction(self, transaction_id: str) -> None:
        response = requests.delete(f"{self.base_url}/transactions/{transaction_id}")
        response.raise_for_status()

    def get_receivables(self) -> Any:
        response = requests.get(f"{self.base_url}/receivables")
        response.raise_for_status()
        return response.json()

    def get_receivable(self, receivable_id: str) -> Any:
        response = requests.get(f"{self.base_url}/receivables/{receivable_id}")
        response.raise_for_status()
        return response.json()

    def create_receivable(self, receivable_data: Dict[str, Any]) -> Any:
        response = requests.post(f"{self.base_url}/receivables", json=receivable_data)
        response.raise_for_status()
        return response.json()

    def delete_receivable(self, receivable_id: str) -> None:
        response = requests.delete(f"{self.base_url}/receivables/{receivable_id}")
        response.raise_for_status()