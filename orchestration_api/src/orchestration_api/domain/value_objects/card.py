from pydantic import BaseModel, constr, validator

class Card(BaseModel):
    card_number: constr(regex=r'^\d{4}$')  # Last 4 digits of the card number
    card_holder_name: str
    card_expiration_date: constr(regex=r'^(0[1-9]|1[0-2])\/\d{2}$')  # MM/YY format
    card_cvv: constr(regex=r'^\d{3}$')  # 3-digit CVV

    @validator('card_expiration_date')
    def validate_expiration_date(cls, value):
        from datetime import datetime
        current_date = datetime.now()
        month, year = map(int, value.split('/'))
        expiration_date = datetime(year + 2000, month, 1)  # Assuming year is in 2000s
        if expiration_date < current_date:
            raise ValueError('Card expiration date must be in the future.')
        return value

    class Config:
        anystr_strip_whitespace = True
        min_anystr_length = 1