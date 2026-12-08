from datetime import datetime
from pydantic import BaseModel, ConfigDict

class EventOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    timestamp: datetime
    source_ip: str
    username: str
    event_type: str
    severity: str
    message: str

class IngestResult(BaseModel):
    accepted: int
    skipped: int
    alerts: int
    detail: str
