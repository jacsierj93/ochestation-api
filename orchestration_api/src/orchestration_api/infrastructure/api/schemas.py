from pydantic import BaseModel, constr
from typing import Optional
from datetime import datetime

class TransactionCreateSchema(BaseModel):
    value: str  # Cadena decimal
    description: str
    method: str  # "debit_card" o "credit_card"
    cardNumber: constr(regex=r'^\d{4}$')  # Últimos 4 dígitos
    cardHolderName: str
    cardExpirationDate: constr(regex=r'^(0[1-9]|1[0-2])\/\d{2}$')  # Formato MM/AA
    cardCvv: constr(regex=r'^\d{3}$')  # 3 dígitos
class TransactionResponseSchema(BaseModel):
    transaction_id: str
    receivable_id: str
    status: str