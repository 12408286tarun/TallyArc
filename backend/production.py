"""Serve the compiled React client after the existing API routes."""
from fastapi.staticfiles import StaticFiles
from backend.main import ROOT, app

app.mount("/", StaticFiles(directory=ROOT / "frontend" / "dist", html=True), name="dashboard-ui")
