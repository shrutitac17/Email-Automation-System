from fastapi import FastAPI
import os, sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from api import ingest
from db.database import engine, Base
from services.background_processor import process_new_signals
import threading

app = FastAPI()
app.include_router(ingest.router)

# ✅ Create DB tables
Base.metadata.create_all(bind=engine)

# ✅ Start background processing thread
threading.Thread(target=process_new_signals, daemon=True).start()
