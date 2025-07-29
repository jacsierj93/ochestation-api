from abc import ABC, abstractmethod

class FeeStrategy(ABC):
    """
    Interfaz abstracta que define el contrato para todas las estrategias
    de cálculo de comisiones de transacciones.
    """
    
    @abstractmethod
    def calculate_fee(self, transaction_value: float) -> float:
        pass 