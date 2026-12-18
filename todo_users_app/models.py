from sqlalchemy import Column, String, Integer, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True, index=True)
    user_name = Column(String)
    tasks = relationship('Task', back_populates='owner')

class Task(Base):
    __tablename__ = 'task'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    is_done = Column(Boolean, default = False)
    owner_id = Column(Integer, ForeignKey('user.id'))
    owner = relationship('User', back_populates='tasks')