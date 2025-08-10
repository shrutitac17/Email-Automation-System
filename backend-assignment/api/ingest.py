from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.orm import Session
from db import schemas, database
from db.schemas import EmailMetadataCreate
from db.schemas import RawEmail

import json
import os

router = APIRouter()

API_KEY = os.getenv("API_KEY")


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/ingest")
def ingest_email(
    payload: schemas.EmailMetadataCreate,
    db: Session = Depends(get_db),
    x_api_key: str = Header(...)
):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API key")


    links_str = json.dumps(payload.links)

    new_email = models.EmailMetadata(
        sender=payload.sender,
        subject=payload.subject,
        timestamp=payload.timestamp,
        links=links_str
    )
    db.add(new_email)
    db.commit()
    db.refresh(new_email)

   
    process_signal(email_id=new_email.id, payload=payload, db=db)

    return {"message": "Email metadata saved", "id": new_email.id}
