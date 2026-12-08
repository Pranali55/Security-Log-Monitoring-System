from app.services.parser import parse_line

def test_parse_valid_line():
    item = parse_line('2026-12-08T10:20:00Z ip=203.0.113.10 user=alice event=login_failed message="Invalid password"')
    assert item is not None
    assert item["source_ip"] == "203.0.113.10"
    assert item["event_type"] == "login_failed"

def test_reject_malformed_line():
    assert parse_line("not a valid log") is None
