from sqlalchemy import Column, Integer, Float, String, DateTime, func
from sqlalchemy.orm import relationship
from config import Base


class Order(Base):
  __tablename__ = "orders"

  id = Column(Integer, primary_key=True, index=True)
  user_id = Column(Integer, nullable=False, index=True)
  total_amount = Column(Float, nullable=False)
  status = Column(String(20), nullable=False, default="PENDING")
  created_at = Column(DateTime(timezone=True), server_default=func.now())

  items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")

