from sqlalchemy import Column, Integer, String, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base
from datetime import datetime

class JobOffer(Base):
    __tablename__ = "job_offers"
    
    id = Column(Integer, primary_key=True, index=True)
    watch_id = Column(Integer, ForeignKey("watches.id"), nullable=False)
    url = Column(String, nullable=False, unique=True)
    title = Column(String, nullable=False)
    description_excerpt = Column(Text, nullable=False)
    discovered_at = Column(DateTime, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relations
    watch = relationship("Watch", back_populates="job_offers")
    feedbacks = relationship("Feedback", back_populates="job_offer")