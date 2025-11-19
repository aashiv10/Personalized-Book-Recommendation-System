"""
FastAPI main application
"""
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from .database import engine, get_db, Base
from .auth.routes import router as auth_router, get_current_user
from .books.routes import router as books_router
from .recommend.routes import router as recommend_router
from .ai.routes import router as ai_router
from .models import User

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI app
app = FastAPI(
    title="AI Book Recommendation API",
    description="A comprehensive book recommendation system with AI-powered summaries",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth_router)
app.include_router(books_router)
app.include_router(recommend_router)
app.include_router(ai_router)


@app.get("/")
def root():
    """
    Root endpoint
    """
    return {
        "message": "AI Book Recommendation API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy"}


# User profile endpoint
@app.get("/profile")
def get_profile(
    current_user: User = Depends(get_current_user)
):
    """
    Get current user's profile
    """
    return {
        "id": current_user.id,
        "email": current_user.email,
        "username": current_user.username,
        "is_admin": current_user.is_admin,
        "created_at": current_user.created_at
    }

