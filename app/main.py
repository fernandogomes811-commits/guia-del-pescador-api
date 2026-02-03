app/main.py
from fastapi import FastAPI
from .routers import rivers

app = FastAPI(title="Guía del Pescador API")

app.include_router(rivers.router)
app/db.py
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(bind=engine, autoflush=False)

Base = declarative_base()
app/models.py
from sqlalchemy import Column, String, Boolean, Float, Integer, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from .db import Base

class River(Base):
    __tablename__ = "rivers"
    id = Column(UUID, primary_key=True)
    name = Column(String)
    country = Column(String)
    description = Column(String)

class RiverZone(Base):
    __tablename__ = "river_zones"
    id = Column(UUID, primary_key=True)
    river_id = Column(UUID, ForeignKey("rivers.id"))
    name = Column(String)
    description = Column(String)
  app/deps.py
from .db import SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
      app/routers/rivers.py

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..deps import get_db
from ..models import River

router = APIRouter(prefix="/rivers", tags=["Rivers"])

@router.get("/")
def list_rivers(db: Session = Depends(get_db)):
    return db.query(River).all()
