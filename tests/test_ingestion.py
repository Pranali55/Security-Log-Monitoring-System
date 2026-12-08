from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.database import Base
from app.services.ingestion import ingest_text
from app.models import SecurityEvent

def test_ingestion_persists_valid_lines():
    engine = create_engine("sqlite://", connect_args={"check_same_thread":False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    session = sessionmaker(bind=engine)()
    log = '2026-12-08T10:20:00Z ip=203.0.113.10 user=alice event=login_failed message="Invalid password"\ninvalid'
    result = ingest_text(session, log)
    assert result["accepted"] == 1
    assert result["skipped"] == 1
    assert session.query(SecurityEvent).count() == 1
    session.close()
