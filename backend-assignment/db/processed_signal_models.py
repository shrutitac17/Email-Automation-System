from sqlalchemy import Column, Integer, String, DateTime, Text
from .database import Base
from datetime import datetime

class EmailMetadata(Base):
    __tablename__ = "email_metadata"

    id = Column(Integer, primary_key=True, index=True)
    sender = Column(String(255))
    subject = Column(String(255))
    timestamp = Column(DateTime, default=datetime.utcnow)
    links = Column(Text)

class ProcessedSignal(Base):
    __tablename__ = "processed_signals"

    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("raw_emails.id"))
    domain_reputation = Column(String(255))
    url_entropy = Column(Float)
    is_spoofed = Column(Boolean)