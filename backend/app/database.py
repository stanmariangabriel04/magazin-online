"""Conexiunea la baza de date (SQLite) folosind SQLAlchemy."""
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = "sqlite:///./magazin.db"

# check_same_thread=False: FastAPI poate folosi conexiunea din thread-uri diferite
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autoflush=False)


class Base(DeclarativeBase):
    """Clasa de bază pentru toate modelele (tabelele)."""


def get_db():
    """Dependență FastAPI: deschide o sesiune pentru o cerere și o închide la final."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
