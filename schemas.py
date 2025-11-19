"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    username: str


class UserCreate(UserBase):
    password: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(UserBase):
    id: int
    is_active: bool
    is_admin: bool
    created_at: datetime

    class Config:
        from_attributes = True


# Book Schemas
class BookBase(BaseModel):
    title: str
    author: str
    genre: str
    description: str
    cover_image: Optional[str] = None
    isbn: Optional[str] = None
    published_year: Optional[int] = None


class BookCreate(BookBase):
    pass


class BookResponse(BookBase):
    id: int
    rating: float
    created_at: datetime

    class Config:
        from_attributes = True


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    genre: Optional[str] = None
    description: Optional[str] = None
    cover_image: Optional[str] = None
    isbn: Optional[str] = None
    published_year: Optional[int] = None


# Rating Schemas
class RatingCreate(BaseModel):
    book_id: int
    rating: int  # 1-5


class RatingResponse(BaseModel):
    id: int
    user_id: int
    book_id: int
    rating: int
    created_at: datetime

    class Config:
        from_attributes = True


# Reading History Schemas
class ReadingHistoryCreate(BaseModel):
    book_id: int
    progress: Optional[float] = 0.0
    status: Optional[str] = "reading"  # reading, completed, want_to_read


class ReadingHistoryResponse(BaseModel):
    id: int
    user_id: int
    book_id: int
    progress: float
    status: str
    created_at: datetime
    updated_at: Optional[datetime] = None
    book: BookResponse

    class Config:
        from_attributes = True


# Recommendation Schemas
class RecommendationResponse(BaseModel):
    book: BookResponse
    score: float
    reason: Optional[str] = None


# AI Summary Schemas
class AISummaryRequest(BaseModel):
    book_title: str


class AISummaryResponse(BaseModel):
    summary: str
    why_read: str
    target_audience: str
    genre: str
    writing_style: str


# Token Schemas
class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    email: Optional[str] = None


