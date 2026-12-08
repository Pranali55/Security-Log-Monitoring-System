from collections import Counter
from datetime import timedelta

SEVERITY = {
    "login_failed": "Medium",
    "login_success": "Low",
    "permission_denied": "High",
    "account_locked": "High",
    "malware_detected": "Critical",
    "suspicious_download": "High",
    "firewall_block": "Medium",
}

def classify(event_type: str) -> str:
    return SEVERITY.get(event_type.lower(), "Low")

def find_alerts(events):
    """Return human-readable alerts based on the uploaded batch."""
    alerts = []
    failed_by_ip = Counter(
        e["source_ip"] for e in events if e["event_type"] == "login_failed"
    )
    for ip, count in failed_by_ip.items():
        if count >= 5:
            alerts.append({
                "severity": "High",
                "event_type": "brute_force_suspected",
                "source_ip": ip,
                "username": "multiple/unknown",
                "message": f"{count} failed login attempts from {ip} in this upload; investigate for possible brute-force activity.",
            })
    for e in events:
        if e["event_type"] in {"malware_detected", "permission_denied", "suspicious_download"}:
            alerts.append({
                "severity": classify(e["event_type"]),
                "event_type": e["event_type"],
                "source_ip": e["source_ip"],
                "username": e["username"],
                "message": e["message"],
            })
    return alerts
