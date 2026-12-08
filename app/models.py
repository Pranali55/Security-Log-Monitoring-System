from datetime import datetime
from sqlalchemy import Column, DateTime, Integer, String, Text
from app.database import Base

class SecurityEvent(Base):
    __tablename__ = "security_events"
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, index=True, nullable=False)
    source_ip = Column(String(64), index=True, default="unknown")
    username = Column(String(128), index=True, default="unknown")
    event_type = Column(String(64), index=True, nullable=False)
    severity = Column(String(16), index=True, nullable=False)
    message = Column(Text, nullable=False)
    raw_line = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
