from sqlalchemy import Column, String, Integer, DateTime, JSON, Float, ForeignKey
from datetime import datetime
from .base import Base

class Node(Base):
    __tablename__ = "nodes"
    
    id = Column(String, primary_key=True, index=True) # Unique identifier
    node_type = Column(String, index=True) # IP, Host, User, Domain, File, Process
    value = Column(String, index=True) # Actual value
    properties = Column(JSON, default=dict)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    risk_score = Column(Float, default=0.0)

class Edge(Base):
    __tablename__ = "edges"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    source_id = Column(String, ForeignKey("nodes.id"), index=True)
    target_id = Column(String, ForeignKey("nodes.id"), index=True)
    relationship_type = Column(String, index=True) # CONNECTS_TO, OWNS, EXECUTES, etc.
    properties = Column(JSON, default=dict)
    first_seen = Column(DateTime, default=datetime.utcnow)
    last_seen = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    weight = Column(Float, default=1.0)
