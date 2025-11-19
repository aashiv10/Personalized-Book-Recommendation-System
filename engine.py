"""
Recommendation Engine: Content-based + Collaborative Filtering
"""
from typing import List, Dict
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sqlalchemy.orm import Session
from ..models import Book, Rating, User
import math


class RecommendationEngine:
    """
    Hybrid recommendation engine combining content-based and collaborative filtering
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.tfidf_vectorizer = None
        self.book_vectors = None
        self.book_ids = None
        self._build_content_model()
    
    def _build_content_model(self):
        """
        Build TF-IDF model for content-based filtering
        """
        # Get all books
        books = self.db.query(Book).all()
        
        if not books:
            return
        
        # Combine title, author, genre, and description for each book
        book_texts = []
        self.book_ids = []
        
        for book in books:
            text = f"{book.title} {book.author} {book.genre} {book.description}"
            book_texts.append(text)
            self.book_ids.append(book.id)
        
        # Create TF-IDF vectors
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=5000,
            stop_words='english',
            ngram_range=(1, 2)
        )
        self.book_vectors = self.tfidf_vectorizer.fit_transform(book_texts)
    
    def _content_based_score(self, book_id: int, top_n: int = 20) -> Dict[int, float]:
        """
        Get content-based similarity scores for a book
        
        Args:
            book_id: ID of the book to find similar books for
            top_n: Number of similar books to return
            
        Returns:
            Dictionary mapping book_id to similarity score
        """
        if book_id not in self.book_ids or self.book_vectors is None:
            return {}
        
        # Find index of the book
        book_index = self.book_ids.index(book_id)
        book_vector = self.book_vectors[book_index]
        
        # Calculate cosine similarity with all books
        similarities = cosine_similarity(book_vector, self.book_vectors).flatten()
        
        # Get top N similar books (excluding the book itself)
        similar_indices = np.argsort(similarities)[::-1][1:top_n+1]
        
        scores = {}
        for idx in similar_indices:
            similar_book_id = self.book_ids[idx]
            scores[similar_book_id] = float(similarities[idx])
        
        return scores
    
    def _collaborative_filtering_score(self, user_id: int, top_n: int = 20) -> Dict[int, float]:
        """
        Get collaborative filtering scores using user-based similarity
        
        Args:
            user_id: ID of the user
            top_n: Number of recommendations to return
            
        Returns:
            Dictionary mapping book_id to predicted rating score
        """
        # Get all user ratings
        all_ratings = self.db.query(Rating).all()
        
        if not all_ratings:
            return {}
        
        # Build user-item matrix
        user_ratings = {}
        for rating in all_ratings:
            if rating.user_id not in user_ratings:
                user_ratings[rating.user_id] = {}
            user_ratings[rating.user_id][rating.book_id] = rating.rating
        
        # Get current user's ratings
        user_books = user_ratings.get(user_id, {})
        
        if not user_books:
            return {}
        
        # Calculate similarity with other users
        user_similarities = {}
        for other_user_id, other_ratings in user_ratings.items():
            if other_user_id == user_id:
                continue
            
            # Find common books
            common_books = set(user_books.keys()) & set(other_ratings.keys())
            
            if len(common_books) < 2:
                continue
            
            # Calculate cosine similarity
            user_vec = [user_books[b] for b in common_books]
            other_vec = [other_ratings[b] for b in common_books]
            
            similarity = np.dot(user_vec, other_vec) / (
                np.linalg.norm(user_vec) * np.linalg.norm(other_vec) + 1e-10
            )
            
            if similarity > 0:
                user_similarities[other_user_id] = similarity
        
        # Predict ratings for books user hasn't rated
        predicted_scores = {}
        all_books = set()
        for ratings in user_ratings.values():
            all_books.update(ratings.keys())
        
        for book_id in all_books:
            if book_id in user_books:
                continue  # Skip books user already rated
            
            numerator = 0
            denominator = 0
            
            for other_user_id, similarity in user_similarities.items():
                if book_id in user_ratings[other_user_id]:
                    rating = user_ratings[other_user_id][book_id]
                    numerator += similarity * rating
                    denominator += abs(similarity)
            
            if denominator > 0:
                predicted_score = numerator / denominator
                predicted_scores[book_id] = predicted_score
        
        # Sort and return top N
        sorted_scores = sorted(predicted_scores.items(), key=lambda x: x[1], reverse=True)
        return dict(sorted_scores[:top_n])
    
    def get_recommendations(
        self,
        user_id: int,
        top_n: int = 10,
        use_content: bool = True,
        use_collaborative: bool = True
    ) -> List[Dict]:
        """
        Get hybrid recommendations for a user
        
        Args:
            user_id: ID of the user
            top_n: Number of recommendations to return
            use_content: Whether to use content-based filtering
            use_collaborative: Whether to use collaborative filtering
            
        Returns:
            List of recommended books with scores
        """
        # Get user's rated books
        user_ratings = self.db.query(Rating).filter(Rating.user_id == user_id).all()
        user_book_ids = {rating.book_id for rating in user_ratings}
        
        # Get content-based scores (based on user's favorite books)
        content_scores = {}
        if use_content and user_ratings:
            # Use top-rated books as seed
            top_rated = sorted(user_ratings, key=lambda x: x.rating, reverse=True)[:3]
            for rating in top_rated:
                similar = self._content_based_score(rating.book_id, top_n=20)
                for book_id, score in similar.items():
                    if book_id not in user_book_ids:
                        content_scores[book_id] = content_scores.get(book_id, 0) + score * (rating.rating / 5.0)
        
        # Get collaborative filtering scores
        cf_scores = {}
        if use_collaborative:
            cf_scores = self._collaborative_filtering_score(user_id, top_n=30)
            # Normalize CF scores to 0-1 range
            if cf_scores:
                max_cf = max(cf_scores.values())
                min_cf = min(cf_scores.values())
                if max_cf > min_cf:
                    cf_scores = {
                        k: (v - min_cf) / (max_cf - min_cf)
                        for k, v in cf_scores.items()
                    }
        
        # Combine scores
        hybrid_scores = {}
        all_book_ids = set(content_scores.keys()) | set(cf_scores.keys())
        
        for book_id in all_book_ids:
            content_score = content_scores.get(book_id, 0)
            cf_score = cf_scores.get(book_id, 0)
            
            if use_content and use_collaborative:
                # Hybrid: average of both
                hybrid_scores[book_id] = (content_score + cf_score) / 2
            elif use_content:
                hybrid_scores[book_id] = content_score
            elif use_collaborative:
                hybrid_scores[book_id] = cf_score
        
        # If no recommendations, use popular books
        if not hybrid_scores:
            popular_books = self.db.query(Book).order_by(Book.rating.desc()).limit(top_n).all()
            return [
                {
                    "book": book,
                    "score": book.rating / 5.0,
                    "reason": "Popular book"
                }
                for book in popular_books
            ]
        
        # Sort by score and get top N
        sorted_books = sorted(hybrid_scores.items(), key=lambda x: x[1], reverse=True)[:top_n]
        
        # Get book objects
        recommendations = []
        for book_id, score in sorted_books:
            book = self.db.query(Book).filter(Book.id == book_id).first()
            if book:
                recommendations.append({
                    "book": book,
                    "score": score,
                    "reason": None  # Will be filled by AI explanation
                })
        
        return recommendations

