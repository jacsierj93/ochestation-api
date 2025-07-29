from .fee_strategy_interface import FeeStrategy

class FeeContext:
    """
    Contexto que utiliza el patrón Strategy para calcular comisiones.
    Permite cambiar dinámicamente entre diferentes estrategias de cálculo.
    """
    
    def __init__(self, strategy: FeeStrategy):
        self._strategy = strategy
    
    def set_strategy(self, strategy: FeeStrategy):
        self._strategy = strategy
    
    def calculate_fee(self, transaction_value: float) -> float:
        return self._strategy.calculate_fee(transaction_value) 