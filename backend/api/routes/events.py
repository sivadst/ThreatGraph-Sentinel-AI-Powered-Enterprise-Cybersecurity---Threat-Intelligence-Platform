from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from typing import List, Optional
from datetime import datetime

from backend.api.deps import get_db, get_current_user
from database.models import Event, User

router = APIRouter()

@router.get("/", response_model=dict)
async def read_events(
    skip: int = 0,
    limit: int = 50,
    severity: Optional[str] = None,
    is_alert: Optional[bool] = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    query = select(Event).order_by(desc(Event.timestamp))
    
    if severity:
        query = query.filter(Event.severity == severity)
    if is_alert is not None:
        query = query.filter(Event.is_alert == is_alert)
        
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    events = result.scalars().all()
    
    return {
        "items": [
            {
                "id": e.id,
                "timestamp": e.timestamp.isoformat(),
                "source": e.source,
                "event_type": e.event_type,
                "severity": e.severity,
                "src_ip": e.src_ip,
                "dst_ip": e.dst_ip,
                "mitre_tactic": e.mitre_tactic,
                "mitre_technique": e.mitre_technique,
                "campaign": e.campaign,
                "risk_score": e.risk_score,
                "is_alert": e.is_alert
            } for e in events
        ],
        "total": len(events) # Note: real total would need a count query
    }
