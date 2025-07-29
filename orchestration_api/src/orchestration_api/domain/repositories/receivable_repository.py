from abc import ABC, abstractmethod
from typing import List
from orchestration_api.domain.entities.receivable import Receivable

class ReceivableRepository(ABC):
    @abstractmethod
    def add(self, receivable: Receivable) -> Receivable:
        pass

    @abstractmethod
    def get(self, receivable_id: str) -> Receivable:
        pass

    @abstractmethod
    def list(self) -> List[Receivable]:
        pass

    @abstractmethod
    def delete(self, receivable_id: str) -> None:
        pass