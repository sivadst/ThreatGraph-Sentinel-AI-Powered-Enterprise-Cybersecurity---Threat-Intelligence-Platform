from sqlalchemy import Column, String, Integer, DateTime, JSON, Text, ForeignKey, Enum
from datetime import datetime
import enum
from .base import Base

class IncidentStatus(str, enum.Enum):
    NEW = "New"
    OPEN = "Open"
    INVESTIGATING = "Investigating"
    CONTAINED = "Contained"
    RESOLVED = "Resolved"
    FALSE_POSITIVE = "False Positive"

class Incident(Base):
    __tablename__ = "incidents"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    severity = Column(String, index=True)
    status = Column(Enum(IncidentStatus), default=IncidentStatus.NEW, index=True)
    assignee_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    related_events = Column(JSON, default=list) # List of event IDs
    related_entities = Column(JSON, default=list) # List of node IDs
    tags = Column(JSON, default=list)
