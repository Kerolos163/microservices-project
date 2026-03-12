from config import Base
from sqlalchemy import Column, Integer, Boolean, Text, String

class User(Base):
  __tablename__ = 'users'
  id = Column(Integer, primary_key=True)
  userName = Column(String(50), nullable=False)
  email = Column(String(80), nullable=False, unique=True)
  password = Column(Text, nullable=False)
  
  def __repr__(self):
    return f"User(userName={self.userName}, email={self.email})"