# Security Log Monitoring System

A portfolio-ready Python security log monitoring dashboard built with FastAPI, SQLAlchemy, SQLite, HTML/CSS/JavaScript, and Chart.js.

## Features

- Upload UTF-8 `.log` or `.txt` files.
- Parse and normalize timestamp, source IP, username, event type, and message.
- Classify events as Low, Medium, High, or Critical.
- Flag batches with five or more failed logins from the same source IP.
- Highlight malware detections, permission denials, and suspicious downloads.
- Dashboard KPIs, severity chart, top source IPs, event table, and severity filter.
- REST API and Swagger documentation.
- SQLite persistence, automated tests, and Docker support.

## Requirements

- Python 3.11+
- Windows 10/11, macOS, or Linux
- Internet connection for installing dependencies and loading the Chart.js CDN asset

## Windows setup (PowerShell)

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```

Open:
- Dashboard: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

If PowerShell blocks virtual-environment activation, run this for the current terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Try the sample data

1. Start the server.
2. Open the dashboard.
3. Upload `sample_logs/authentication.log`.
4. Review the event list, severity chart, and top IP list.
5. You should see a high-severity brute-force indicator for the repeated failed login sample.

## Log format

Each line must follow this structure:

```text
2026-12-08T10:20:00Z ip=203.0.113.10 user=alice event=login_failed message="Invalid password"
```

Supported event types include `login_failed`, `login_success`, `permission_denied`, `account_locked`, `malware_detected`, `suspicious_download`, and `firewall_block`. Unknown event types are accepted with Low severity.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/ingest` | Upload a `.log` or `.txt` file |
| GET | `/api/events` | List events; optional `severity`, `event_type`, `ip`, `limit` filters |
| GET | `/api/dashboard/summary` | Dashboard summary metrics |

## Run tests

```powershell
pytest -v
```

## Docker

```powershell
docker compose up --build
```

The SQLite database is persisted in the local `data` directory.

## GitHub upload

Create a repository named `Security-Log-Monitoring-System`, then run from this project folder:

```powershell
git init
git add .
git commit -m "Initial commit: Security Log Monitoring System"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Security-Log-Monitoring-System.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username.

## Resume project description

**Security Log Monitoring System | Python, FastAPI, SQLAlchemy, SQLite, JavaScript**
- Developed a security log monitoring dashboard to ingest, parse, normalize, and analyze authentication and application log records.
- Implemented severity classification and rule-based detection for repeated failed logins, malware indicators, permission denials, and suspicious downloads.
- Built REST APIs, searchable event views, summary metrics, and persistent event storage using FastAPI and SQLite.

## Important scope and limitations

This is a learning/portfolio project, not a production SIEM. It analyzes uploaded log files only; it does not collect logs continuously, monitor endpoints, block IP addresses, enrich IP reputation, or guarantee detection of attacks. The brute-force rule operates on each uploaded batch rather than a rolling time window. Treat alerts as leads for investigation, not proof of compromise. Use synthetic or authorized logs and remove secrets/personal data before uploading.
