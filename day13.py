from sqlalchemy import create_engine, Column, Integer, Float, String
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = 'sqlite:///./day13_orm.db'
engine = create_engine(DATABASE_URL, connect_args={'check_same_thread':False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

class CurrencyRate(Base):
    __tablename__ = 'rates'
    id = Column(Integer, primary_key = True, index = True)
    timestamp = Column(String)
    usd = Column(Float)
    eur = Column(Float)
    cny = Column(Float)

Base.metadata.create_all(bind=engine)


if __name__ == '__main__':
    db = SessionLocal()
    new_item = CurrencyRate(timestamp='2026-12-09 21:12:30', usd=1, eur=2, cny=0.4)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    new_item = CurrencyRate(timestamp='2026-12-09 21:13:40', usd=1.1, eur=2.03, cny=0.57)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    all_items = db.query(CurrencyRate).all()
    for item in all_items:
        print(item.id, item.timestamp, item.usd, item.eur, item.cny)
    db.close()