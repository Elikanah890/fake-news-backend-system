# app/schemas.py

from pydantic import BaseModel, EmailStr
from datetime import datetime

# ---------------------------
# USER SCHEMAS
# ---------------------------

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

# ---------------------------
# NEWS SCHEMAS
# ---------------------------

class NewsBase(BaseModel):
    news_text: str
    prediction: str

class NewsCreate(BaseModel):
    news_text: str

class NewsOut(NewsBase):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True
