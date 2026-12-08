from app.services.detector import classify, find_alerts

def test_classify_known_event():
    assert classify("malware_detected") == "Critical"

def test_detect_failed_login_burst():
    events = [{"source_ip":"203.0.113.5","event_type":"login_failed","username":"x","message":"bad"} for _ in range(5)]
    alerts = find_alerts(events)
    assert len(alerts) == 1
    assert alerts[0]["event_type"] == "brute_force_suspected"
