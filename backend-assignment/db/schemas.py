from sqlalchemy import Column, Integer, String, DateTime, JSON, ForeignKey, Float, Boolean
from db.database import Base
from pydantic import BaseModel
from typing import List
from datetime import datetime

class RawEmail(Base):
    __tablename__ = "raw_emails"

    id = Column(Integer, primary_key=True, index=True)
    sender = Column(String(255))
    subject = Column(String(255))
    timestamp = Column(DateTime)
    links = Column(JSON)

class EmailMetadataCreate(BaseModel):
    sender: str
    subject: str
    timestamp: datetime
    links: List[str]
class ProcessedSignal(Base):
    __tablename__ = "processed_signals"

    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("raw_emails.id"))
    domain_reputation = Column(String(255))
    url_entropy = Column(Float)
    is_spoofed = Column(Boolean)