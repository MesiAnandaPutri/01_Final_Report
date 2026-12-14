"""Backend dashboard. Jalankan: uvicorn app:app"""
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

BASE = Path(__file__).parent
app = FastAPI(title="Dashboard Keterlambatan Penerbangan")

app.mount("/", StaticFiles(directory=BASE / "static", html=True), name="static")