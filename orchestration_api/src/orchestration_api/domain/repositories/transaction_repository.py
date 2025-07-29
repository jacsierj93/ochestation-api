from abc import ABC, abstractmethod
from typing import List
from orchestration_api.domain.entities.transaction import Transaction

class TransactionRepository(ABC):
    @abstractmethod
    def add(self, transaction: Transaction) -> None:
        pass

    @abstractmethod
    def get(self, transaction_id: str) -> Transaction:
        pass

    @abstractmethod
    def list(self) -> List[Transaction]:
        pass

    @abstractmethod
    def delete(self, transaction_id: str) -> None:
        pass