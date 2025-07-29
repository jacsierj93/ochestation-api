from typing import Any, Dict
from datetime import datetime, timedelta
from orchestration_api.domain.entities.transaction import Transaction
from orchestration_api.domain.entities.receivable import Receivable
from orchestration_api.domain.repositories.transaction_repository import TransactionRepository
from orchestration_api.domain.repositories.receivable_repository import ReceivableRepository
from orchestration_api.domain.services.id_generator_interface import IdGeneratorInterface as IdGenerator
from orchestration_api.domain.services.FeeStrategy import (
    DebitCardFeeStrategy, 
    CreditCardFeeStrategy
)
from orchestration_api.infrastructure.api.schemas import TransactionCreateSchema
from orchestration_api.domain.value_objects.card_expiration_date import CardExpirationDate

class CreateTransaction:
    DEBIT_CARD = "debit_card"
    CREDIT_CARD = "credit_card"

    def __init__(self, 
                 transaction_repo: TransactionRepository, 
                 receivable_repo: ReceivableRepository, 
                 id_generator: IdGenerator):
        self.transaction_repo = transaction_repo
        self.receivable_repo = receivable_repo
        self.id_generator = id_generator

    def execute(self, transaction_data: TransactionCreateSchema) -> Dict[str, Any]:
        # if self.idempotency_key_manager.is_key_used(idempotency_key):
        #     return {"status": "duplicate", "message": "Transaction already processed."}

        transaction_id = self.id_generator.get_next_id()
        transaction = Transaction(
            id=transaction_id,
            value=transaction_data.value,
            description=transaction_data.description,
            method=transaction_data.method,
            card_number=transaction_data.cardNumber,
            card_holder_name=transaction_data.cardHolderName,
            card_expiration_date=CardExpirationDate(transaction_data.cardExpirationDate),
            card_cvv=transaction_data.cardCvv
        )

        fee = self._calculate_fee(transaction)
        receivable_amount = float(transaction.value) - fee
        receivable_status = "paid" if transaction.method ==self.DEBIT_CARD else "waiting_funds"

        receivable = Receivable(
            id=self.id_generator.get_next_id(),
            transaction_id=transaction.id,
            status=receivable_status,
            create_date=datetime.now().isoformat(),
            subtotal=transaction.value,
            discount="0.00",
            total=str(receivable_amount)
        )

        try:
            self.transaction_repo.add(transaction)
            self.receivable_repo.add(receivable)
        except Exception as e:
            self.rollback(transaction.id)
            raise e

        return {
            "transaction_id": transaction.id,
            "receivable_id": receivable.id,
            "status": "success"
        }
    
    def _calculate_fee(self, transaction: Transaction) -> float:
        if transaction.method == self.DEBIT_CARD:
            strategy = DebitCardFeeStrategy()
        else:
            strategy = CreditCardFeeStrategy()
        
        return strategy.calculate_fee(float(transaction.value))
    
    def rollback(self, transaction_id: str) -> None:
        transaction = self.transaction_repo.get(transaction_id)
        if transaction:
            self.transaction_repo.delete(transaction_id)
            receivable = self.receivable_repo.get(transaction_id)
            if receivable:
                self.receivable_repo.delete(receivable.id)