from dataclasses import dataclass
from decimal import Decimal
from typing import Optional
from orchestration_api.domain.value_objects.card_expiration_date import CardExpirationDate

@dataclass
class Transaction:
    id: str
    value: Decimal
    description: str
    method: str
    card_number: str  # Store only the last 4 digits
    card_holder_name: str
    card_expiration_date: CardExpirationDate  # Using value object
    card_cvv: str  # CVV is sensitive information

    def __post_init__(self):
        if self.method not in ['debit_card', 'credit_card']:
            raise ValueError("Payment method must be 'debit_card' or 'credit_card'")