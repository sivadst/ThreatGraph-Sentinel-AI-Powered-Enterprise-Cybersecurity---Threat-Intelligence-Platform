from sqlalchemy import Column, String, Integer, DateTime, Boolean, Enum
from datetime import datetime
import enum
from .base import Base

class RoleEnum(str, enum.Enum):
    ADMIN = "Administrator"
    SOC_MANAGER = "SOC Manager"
    TIER_1 = "Tier-1 Analyst"
    TIER_2 = "Tier-2 Analyst"
    TIER_3 = "Tier-3 Analyst"
    THREAT_HUNTER = "Threat Hunter"
    VIEWER = "Viewer"

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), default=RoleEnum.VIEWER, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
