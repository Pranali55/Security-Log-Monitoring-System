from pathlib import Path
from fastapi import FastAPI, Depends, File, HTTPException, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app.config import MAX_UPLOAD_BYTES
from app.routers import events, dashboard
from app.services.ingestion import ingest_text

BASE_DIR = Path(__file__).resolve().parent
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Security Log Monitoring System", version="1.0.0",
              description="Upload security logs, normalize events, and flag suspicious patterns.")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")
app.include_router(events.router)
app.include_router(dashboard.router)

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/api/ingest")
async def upload_log(file: UploadFile = File(...), db: Session = Depends(get_db)):
    if not file.filename or not file.filename.lower().endswith((".log", ".txt")):
        raise HTTPException(status_code=400, detail="Upload a .log or .txt file.")
    content = await file.read(MAX_UPLOAD_BYTES + 1)
    if len(content) > MAX_UPLOAD_BYTES:
        raise HTTPException(status_code=413, detail=f"File exceeds {MAX_UPLOAD_BYTES} bytes.")
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="Log file must be UTF-8 encoded.")
    return ingest_text(db, text)

@app.get("/health")
def health():
    return {"status": "ok"}
