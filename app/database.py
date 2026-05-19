from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings


Database_url= settings.DATABASE_URL

engine = create_engine(Database_url)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit= False)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()