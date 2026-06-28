from sqlalchemy import Column, String, Integer, DateTime, JSON, Float, ForeignKey, Boolean
from datetime import datetime
from .base import Base

class Event(Base):
    __tablename__ = "events"
    
    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    source = Column(String, index=True) # e.g., Firewall, Windows Event Log, EDR
    event_type = Column(String, index=True) # e.g., Network Connection, Process Creation
    severity = Column(String, index=True)
    src_ip = Column(String, index=True, nullable=True)
    dst_ip = Column(String, index=True, nullable=True)
    src_port = Column(Integer, nullable=True)
    dst_port = Column(Integer, nullable=True)
    username = Column(String, index=True, nullable=True)
    hostname = Column(String, index=True, nullable=True)
    process_name = Column(String, nullable=True)
    file_hash = Column(String, index=True, nullable=True)
    mitre_tactic = Column(String, index=True, nullable=True)
    mitre_technique = Column(String, index=True, nullable=True)
    campaign = Column(String, index=True, nullable=True) # APT campaign identifier if applicable
    raw_data = Column(JSON) # Full event payload
    risk_score = Column(Float, default=0.0)
    is_alert = Column(Boolean, default=False)
