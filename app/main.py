# app/main.py

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app import database, crud, models, schemas, ml_model

# ---------------------------
# Create database tables
# ---------------------------
models.Base.metadata.create_all(bind=database.engine)

# ---------------------------
# Initialize FastAPI app
# ---------------------------
app = FastAPI(title="Fake News Detection API")

# ---------------------------
# Enable CORS for frontend
# ---------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Replace "*" with ["http://localhost:3000"] for React frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------
# Dependency for DB session
# ---------------------------
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---------------------------
# 👤 USER ROUTES
# ---------------------------

@app.post("/users/", response_model=schemas.UserOut)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    """ Register a new user """
    db_user = crud.get_user_by_email(db, user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return crud.create_user(db, user)


@app.get("/users/{user_id}", response_model=schemas.UserOut)
def read_user(user_id: int, db: Session = Depends(get_db)):
    """ Get user by ID """
    db_user = crud.get_user(db, user_id=user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user

# ---------------------------
# 📰 NEWS PREDICTION ROUTES
# ---------------------------

@app.post("/predict/", response_model=schemas.NewsOut)
def predict_news(news: schemas.NewsCreate, db: Session = Depends(get_db)):
    """ Predict whether news is fake or real, and save to DB """
    prediction = ml_model.predict_news(news.news_text)
    db_news = crud.create_news(db, news, prediction)
    return db_news


@app.get("/news/{news_id}", response_model=schemas.NewsOut)
def read_news(news_id: int, db: Session = Depends(get_db)):
    """ Get a single news prediction by ID """
    db_news = crud.get_news(db, news_id=news_id)
    if not db_news:
        raise HTTPException(status_code=404, detail="News not found")
    return db_news


@app.get("/news/", response_model=list[schemas.NewsOut])
def list_news(db: Session = Depends(get_db)):
    """ Get all news predictions """
    return crud.get_all_news(db)

# ---------------------------
# Root endpoint
# ---------------------------
@app.get("/")
def root():
    return {"message": "Fake News Detection API is running!"}
