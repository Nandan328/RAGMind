from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db.model import Base
import os
from dotenv import load_dotenv

load_dotenv()


engine = create_engine(
    os.getenv("DATABASE_URL"),
    pool_pre_ping=True,
    pool_recycle=300,
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
