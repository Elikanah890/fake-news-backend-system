# app/database.py

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# MySQL connection URL using root with URL-encoded password
DATABASE_URL = "mysql+pymysql://root:Elkanahbaha%402007@localhost/fake_news_db"

# Create the engine
engine = create_engine(DATABASE_URL, echo=True, future=True)

# SessionLocal class: each instance will be a database session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all ORM models
Base = declarative_base()

# Dependency for getting DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
