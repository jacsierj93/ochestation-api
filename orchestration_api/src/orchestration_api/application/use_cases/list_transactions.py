from typing import List
from orchestration_api.domain.repositories.transaction_repository import TransactionRepository
from orchestration_api.domain.entities.transaction import Transaction

class ListTransactions:
    def __init__(self, transaction_repository: TransactionRepository):
        self.transaction_repository = transaction_repository

    def execute(self) -> List[Transaction]:
        transactions = self.transaction_repository.list()
        return transactions