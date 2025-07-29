from datetime import datetime
from dataclasses import dataclass

@dataclass
class Receivable:
    id: str
    transaction_id: str
    status: str
    create_date: datetime
    subtotal: str
    discount: str
    total: str

    def calculate_total(self) -> str:
        subtotal_value = float(self.subtotal)
        discount_value = float(self.discount)
        total_value = subtotal_value - discount_value
        return f"{total_value:.2f}"