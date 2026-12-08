from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models import SecurityEvent

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])

@router.get("/summary")
def summary(db: Session = Depends(get_db)):
    total = db.query(func.count(SecurityEvent.id)).scalar() or 0
    by_severity = dict(
        db.query(SecurityEvent.severity, func.count(SecurityEvent.id))
        .group_by(SecurityEvent.severity).all()
    )
    by_type = dict(
        db.query(SecurityEvent.event_type, func.count(SecurityEvent.id))
        .group_by(SecurityEvent.event_type).all()
    )
    top_ips = db.query(
        SecurityEvent.source_ip, func.count(SecurityEvent.id).label("count")
    ).group_by(SecurityEvent.source_ip).order_by(func.count(SecurityEvent.id).desc()).limit(5).all()
    return {
        "total_events": total,
        "severity": by_severity,
        "event_types": by_type,
        "top_ips": [{"ip": ip, "count": count} for ip, count in top_ips],
    }
