import re
from datetime import datetime, timezone

# Supported sample format:
# 2026-12-08T10:20:00Z ip=203.0.113.10 user=alice event=login_failed message="Invalid password"
LINE_RE = re.compile(
    r'^(?P<timestamp>\S+)\s+ip=(?P<ip>\S+)\s+user=(?P<user>\S+)\s+'
    r'event=(?P<event>[a-zA-Z0-9_]+)\s+message="(?P<message>.*)"$'
)

def parse_line(line: str):
    match = LINE_RE.match(line.strip())
    if not match:
        return None
    data = match.groupdict()
    try:
        timestamp = datetime.fromisoformat(data["timestamp"].replace("Z", "+00:00"))
        if timestamp.tzinfo is not None:
            timestamp = timestamp.astimezone(timezone.utc).replace(tzinfo=None)
    except ValueError:
        return None
    return {
        "timestamp": timestamp,
        "source_ip": data["ip"][:64],
        "username": data["user"][:128],
        "event_type": data["event"].lower(),
        "message": data["message"][:2000],
        "raw_line": line[:4000],
    }
