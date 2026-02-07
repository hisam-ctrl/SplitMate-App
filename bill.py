from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Bill(Base):
    __tablename__ = "bills"
    
    id = Column(Integer, primary_key=True, index=True)
    group_id = Column(Integer, ForeignKey('groups.id'))
    payer_id = Column(Integer, ForeignKey('users.id'))
    description = Column(String)
    amount = Column(Float)
    split_data = Column(JSON)  # {"user_id": amount, ...}
    sarcastic_comment = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    group = relationship("Group", back_populates="bills")
    payer = relationship("User", back_populates="bills")