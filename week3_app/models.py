from database import Base
from sqlalchemy import Column, Integer, String, Float

class CurrencyRate(Base):
    __tablename__ = 'rates'
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(String)
    usd = Column(Float)
    eur = Column(Float)
    cny = Column(Float)

