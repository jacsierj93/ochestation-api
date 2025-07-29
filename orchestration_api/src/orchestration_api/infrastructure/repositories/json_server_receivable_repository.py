from typing import Any, Dict, Optional, List
from ..http.json_server_client import JsonServerClient
from orchestration_api.domain.repositories.receivable_repository import ReceivableRepository
from orchestration_api.domain.entities.receivable import Receivable

class JsonServerReceivableRepository(ReceivableRepository):
    def __init__(self, client: JsonServerClient):
        self.client = client

    def add(self, receivable: Receivable) -> Receivable:
        receivable_data = {
            "id": receivable.id,
            "transaction_id": receivable.transaction_id,
            "status": receivable.status,
            "create_date": receivable.create_date,
            "subtotal": receivable.subtotal,
            "discount": receivable.discount,
            "total": receivable.total
        }
        result = self.client.create_receivable(receivable_data)
        return Receivable(**result)

    def get(self, receivable_id: str) -> Receivable:
        try:
            receivable_data = self.client.get_receivable(receivable_id)
            if receivable_data:
                return Receivable(**receivable_data)
            return None
        except Exception:
            return None

    def list(self) -> List[Receivable]:
        receivables_data = self.client.get_receivables()
        return [Receivable(**receivable_data) for receivable_data in receivables_data]

    def delete(self, receivable_id: str) -> None:
        self.client.delete_receivable(receivable_id)