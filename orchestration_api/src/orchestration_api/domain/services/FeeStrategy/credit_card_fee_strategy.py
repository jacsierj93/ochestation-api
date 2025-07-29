from .fee_strategy_interface import FeeStrategy

class CreditCardFeeStrategy(FeeStrategy):
    """
    Estrategia para calcular comisiones de transacciones con tarjetas de crédito.
    Aplica una comisión del 4% sobre el valor de la transacción.
    """
    
    def __init__(self):
        self.fee_rate = 0.04  # 4% de comisión
    
    def calculate_fee(self, transaction_value: float) -> float:
        
        return transaction_value * self.fee_rate 