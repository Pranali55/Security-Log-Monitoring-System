from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc
from app.database import get_db
from app.models import SecurityEvent
from app.schemas import EventOut

router = APIRouter(prefix="/api/events", tags=["events"])

@router.get("", response_model=list[EventOut])
def list_events(
    severity: str | None = Query(default=None),
    event_type: str | None = Query(default=None),
    ip: str | None = Query(default=None),
    limit: int = Query(default=100, ge=1, le=500),
    db: Session = Depends(get_db),
):
    query = db.query(SecurityEvent)
    if severity:
        query = query.filter(SecurityEvent.severity == severity)
    if event_type:
        query = query.filter(SecurityEvent.event_type == event_type)
    if ip:
        query = query.filter(SecurityEvent.source_ip.contains(ip))
    return query.order_by(desc(SecurityEvent.timestamp)).limit(limit).all()
