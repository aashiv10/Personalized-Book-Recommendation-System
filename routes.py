"""
Recommendation routes
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models import User, Rating, Book
from ..schemas import RecommendationResponse, RatingCreate, RatingResponse
from ..auth.routes import get_current_user
from .engine import RecommendationEngine

router = APIRouter(prefix="/recommend", tags=["Recommendations"])


@router.get("/", response_model=List[RecommendationResponse])
def get_recommendations(
    top_n: int = 10,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get personalized book recommendations for the current user
    
    Args:
        top_n: Number of recommendations to return
        db: Database session
        current_user: Current authenticated user
        
    Returns:
        List of recommended books with scores
    """
    engine = RecommendationEngine(db)
    recommendations = engine.get_recommendations(
        user_id=current_user.id,
        top_n=top_n,
        use_content=True,
        use_collaborative=True
    )
    
    return [
        RecommendationResponse(
            book=rec["book"],
            score=rec["score"],
            reason=rec.get("reason")
        )
        for rec in recommendations
    ]


@router.post("/rate", response_model=RatingResponse, status_code=status.HTTP_201_CREATED)
def rate_book(
    rating_data: RatingCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Rate a book (1-5 scale)
    
    Args:
        rating_data: Rating data (book_id, rating)
        db: Database session
        current_user: Current authenticated user
        
    Returns:
        Created rating object
        
    Raises:
        HTTPException: If book not found or rating invalid
    """
    # Validate rating
    if rating_data.rating < 1 or rating_data.rating > 5:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Rating must be between 1 and 5"
        )
    
    # Check if book exists
    book = db.query(Book).filter(Book.id == rating_data.book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Book not found"
        )
    
    # Check if user already rated this book
    existing_rating = db.query(Rating).filter(
        Rating.user_id == current_user.id,
        Rating.book_id == rating_data.book_id
    ).first()
    
    if existing_rating:
        # Update existing rating
        existing_rating.rating = rating_data.rating
        db.commit()
        db.refresh(existing_rating)
        rating = existing_rating
    else:
        # Create new rating
        rating = Rating(
            user_id=current_user.id,
            book_id=rating_data.book_id,
            rating=rating_data.rating
        )
        db.add(rating)
        db.commit()
        db.refresh(rating)
    
    # Update book's average rating
    all_ratings = db.query(Rating).filter(Rating.book_id == rating_data.book_id).all()
    if all_ratings:
        avg_rating = sum(r.rating for r in all_ratings) / len(all_ratings)
        book.rating = round(avg_rating, 2)
        db.commit()
    
    return rating


@router.get("/history")
def get_reading_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get user's reading history and ratings
    
    Args:
        db: Database session
        current_user: Current authenticated user
        
    Returns:
        User's ratings and reading history
    """
    ratings = db.query(Rating).filter(Rating.user_id == current_user.id).all()
    
    return {
        "ratings": [
            {
                "book_id": r.book_id,
                "rating": r.rating,
                "created_at": r.created_at
            }
            for r in ratings
        ],
        "total_rated": len(ratings)
    }

