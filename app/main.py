from datetime import datetime, timezone
import os
from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from .db import init_db, get_conn

app = FastAPI(title="Training Portal")
templates = Jinja2Templates(directory=str(Path(__file__).resolve().parent / "templates"))

@app.on_event("startup")
def startup():
    init_db()

@app.get("/t/{token}", response_class=HTMLResponse)
def training_landing(token: str, request: Request):
    conn = get_conn()
    try:
        user = conn.execute("SELECT id, label FROM users WHERE token = ?", (token,)).fetchone()
        if not user:
            raise HTTPException(status_code=404, detail="Not found")

        ip = request.client.host if request.client else None
        user_agent = request.headers.get("user-agent")
        clicked_at = datetime.now(timezone.utc).isoformat()

        conn.execute(
            "INSERT INTO clicks (user_id, clicked_at, ip, user_agent) VALUES (?, ?, ?, ?)",
            (user["id"], clicked_at, ip, user_agent),
        )
        conn.commit()

        return templates.TemplateResponse(
            "landing.html",
            {
                "request": request,
                "label": user["label"],
                "clicked_at": clicked_at,
            },
        )
    finally:
        conn.close()

@app.get("/health")
def health():
    return {"ok": True}

@app.get("/admin", response_class=HTMLResponse)
def admin(request: Request, token: str | None = None):
    admin_token = os.environ.get("ADMIN_TOKEN")
    if not admin_token or token != admin_token:
        raise HTTPException(status_code=401, detail="Unauthorized")

    conn = get_conn()
    try:
        rows = conn.execute(
            """
            SELECT u.label, c.clicked_at, c.ip, c.user_agent
            FROM clicks c
            JOIN users u ON u.id = c.user_id
            ORDER BY c.clicked_at DESC
            LIMIT 1000
            """
        ).fetchall()
        total = conn.execute("SELECT COUNT(*) AS n FROM clicks").fetchone()["n"]
    finally:
        conn.close()

    return templates.TemplateResponse(
        "admin.html",
        {"request": request, "rows": rows, "total": total},
    )
