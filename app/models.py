# app/models.py

from sqlalchemy import Column, Integer, String, Text, DateTime, func
from .database import Base

class Submission(Base):
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True, index=True)
    news_text = Column(Text, nullable=False)         # The raw news/article
    prediction = Column(String(10), nullable=False)  # "fake" or "true"
    created_at = Column(DateTime(timezone=True), server_default=func.now())
