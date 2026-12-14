from pydantic import BaseModel

class TypeRates(BaseModel):
    USD: float
    EUR: float
    CNY: float
    note: str = 'Запишите курсы валют'

