# app/crud.py

from sqlalchemy.orm import Session
from datetime import datetime
from . import models, schemas

# ---------------------------
# 📰 NEWS SUBMISSION CRUD
# ---------------------------

def create_news(db: Session, news: schemas.NewsCreate, prediction: str):
    """Create a new news submission with prediction"""
    db_news = models.Submission(
        news_text=news.news_text,  # use .news_text from schema
        prediction=prediction,
        created_at=datetime.now()
    )
    db.add(db_news)
    db.commit()
    db.refresh(db_news)
    return db_news

def get_news(db: Session, news_id: int):
    """Get a single news submission by ID"""
    return db.query(models.Submission).filter(models.Submission.id == news_id).first()

def get_all_news(db: Session, skip: int = 0, limit: int = 100):
    """Get all news submissions"""
    return db.query(models.Submission).offset(skip).limit(limit).all()


# ---------------------------
# 👤 USER CRUD (if needed)
# ---------------------------

def create_user(db: Session, user: schemas.UserCreate):
    """Create a new user"""
    db_user = models.User(
        name=user.name,
        email=user.email,
        password=user.password  # consider hashing in production!
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, user_id: int):
    """Get a single user by ID"""
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_email(db: Session, email: str):
    """Get a single user by email"""
    return db.query(models.User).filter(models.User.email == email).first()
