from app.models import SecurityEvent
from app.services.parser import parse_line
from app.services.detector import classify, find_alerts

def ingest_text(db, text: str):
    parsed, skipped = [], 0
    for line in text.splitlines():
        if not line.strip():
            continue
        item = parse_line(line)
        if item is None:
            skipped += 1
            continue
        item["severity"] = classify(item["event_type"])
        parsed.append(item)

    for item in parsed:
        db.add(SecurityEvent(**item))
    db.commit()
    return {"accepted": len(parsed), "skipped": skipped, "alerts": len(find_alerts(parsed))}
