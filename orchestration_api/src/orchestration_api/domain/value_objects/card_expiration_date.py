from datetime import datetime
from typing import Union
from pydantic import BaseModel, validator

class CardExpirationDate():
    value: str

    def __init__(self, value: str) -> str:
        if not value or len(value) != 5 or value[2] != '/':
            raise ValueError("La fecha de expiración de la tarjeta debe estar en formato MM/AA")
        
        try:
            mes, anio = value.split('/')
            mes = int(mes)
            anio = int(anio)
            
            if not (1 <= mes <= 12):
                raise ValueError("El mes de expiración de la tarjeta no es válido")
            
            # Convertir año a formato completo (por ejemplo, 24 -> 2024)
            anio_actual = datetime.now().year % 100
            siglo_actual = datetime.now().year - anio_actual
            anio_completo = siglo_actual + anio
            ahora = datetime.now()
            
            # La tarjeta expira al final del mes, así que sumamos un mes y restamos un día
            if mes == 12:
                fecha_fin_mes = datetime(anio_completo + 1, 1, 1)
            else:
                fecha_fin_mes = datetime(anio_completo, mes + 1, 1)
                
            if ahora >= fecha_fin_mes:
                raise ValueError("La tarjeta está expirada")
                
        except Exception:
            raise ValueError("La fecha de expiración de la tarjeta no es válida")
        
        self.value = value

    def __str__(self) -> str:
        return self.value

    def __repr__(self) -> str:
        return f"CardExpirationDate(value='{self.value}')"