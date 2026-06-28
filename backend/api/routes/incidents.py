from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from typing import Optional
from datetime import datetime
from pydantic import BaseModel

from backend.api.deps import get_db, get_current_user
from database.models import Incident, IncidentStatus, User, Event

router = APIRouter()

class IncidentCreate(BaseModel):
    title: str
    description: Optional[str] = None
    severity: str
    related_events: list[int] = []

@router.get("/", response_model=dict)
async def read_incidents(
    skip: int = 0,
    limit: int = 50,
    status: Optional[IncidentStatus] = None,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    query = select(Incident).order_by(desc(Incident.created_at))
    
    if status:
        query = query.filter(Incident.status == status)
        
    query = query.offset(skip).limit(limit)
    
    result = await db.execute(query)
    incidents = result.scalars().all()
    
    return {
        "items": [
            {
                "id": i.id,
                "title": i.title,
                "description": i.description,
                "severity": i.severity,
                "status": i.status,
                "created_at": i.created_at.isoformat(),
                "assignee_id": i.assignee_id
            } for i in incidents
        ]
    }

@router.post("/")
async def create_incident(
    incident_in: IncidentCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db)
):
    new_incident = Incident(
        title=incident_in.title,
        description=incident_in.description,
        severity=incident_in.severity,
        related_events=incident_in.related_events
    )
    
    db.add(new_incident)
    await db.commit()
    await db.refresh(new_incident)
    
    return {
        "id": new_incident.id,
        "title": new_incident.title,
        "description": new_incident.description,
        "severity": new_incident.severity,
        "status": new_incident.status,
        "created_at": new_incident.created_at.isoformat()
    }
