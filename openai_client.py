"""
OpenAI API client for generating book summaries and explanations
"""
import openai
import os
from dotenv import load_dotenv
from typing import Dict, Optional

load_dotenv()

# Initialize OpenAI client
openai.api_key = os.getenv("OPENAI_API_KEY")


def generate_book_summary(book_title: str, author: str, genre: str, description: str) -> Dict[str, str]:
    """
    Generate AI-powered book summary using OpenAI
    
    Args:
        book_title: Title of the book
        author: Author of the book
        genre: Genre of the book
        description: Book description
        
    Returns:
        Dictionary containing summary, why_read, target_audience, genre, writing_style
    """
    prompt = f"""You are a book expert. Provide a comprehensive analysis of the following book:

Title: {book_title}
Author: {author}
Genre: {genre}
Description: {description}

Please provide:
1. A short summary (150-200 words) of what the book is about
2. Why you should read it (2-3 sentences)
3. Who this book is good for (target audience)
4. The genre and writing style

Format your response as:
SUMMARY: [your summary here]
WHY_READ: [why you should read it]
TARGET_AUDIENCE: [who this book is good for]
GENRE: [genre]
WRITING_STYLE: [writing style description]
"""

    try:
        response = openai.ChatCompletion.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o"),
            messages=[
                {"role": "system", "content": "You are a knowledgeable book reviewer and literary expert."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500,
            temperature=0.7
        )
        
        content = response.choices[0].message.content
        
        # Parse the response
        result = {
            "summary": "",
            "why_read": "",
            "target_audience": "",
            "genre": genre,
            "writing_style": ""
        }
        
        # Extract sections
        lines = content.split("\n")
        current_section = None
        current_text = []
        
        for line in lines:
            if line.startswith("SUMMARY:"):
                current_section = "summary"
                current_text = [line.replace("SUMMARY:", "").strip()]
            elif line.startswith("WHY_READ:"):
                if current_section:
                    result[current_section] = " ".join(current_text)
                current_section = "why_read"
                current_text = [line.replace("WHY_READ:", "").strip()]
            elif line.startswith("TARGET_AUDIENCE:"):
                if current_section:
                    result[current_section] = " ".join(current_text)
                current_section = "target_audience"
                current_text = [line.replace("TARGET_AUDIENCE:", "").strip()]
            elif line.startswith("GENRE:"):
                if current_section:
                    result[current_section] = " ".join(current_text)
                current_section = "genre"
                current_text = [line.replace("GENRE:", "").strip()]
            elif line.startswith("WRITING_STYLE:"):
                if current_section:
                    result[current_section] = " ".join(current_text)
                current_section = "writing_style"
                current_text = [line.replace("WRITING_STYLE:", "").strip()]
            elif current_section and line.strip():
                current_text.append(line.strip())
        
        # Add last section
        if current_section:
            result[current_section] = " ".join(current_text)
        
        # Fallback if parsing fails
        if not result["summary"]:
            result["summary"] = content[:300]
            result["why_read"] = "This book offers an engaging reading experience."
            result["target_audience"] = "General readers interested in this genre."
            result["writing_style"] = "Engaging and well-written."
        
        return result
        
    except Exception as e:
        # Fallback response
        return {
            "summary": f"{book_title} by {author} is a {genre} novel. {description[:200]}",
            "why_read": "This book offers an engaging story and well-developed characters.",
            "target_audience": "Readers who enjoy {genre} novels.",
            "genre": genre,
            "writing_style": "Engaging narrative style."
        }


def explain_recommendation(
    user_ratings: list,
    recommended_book: Dict,
    user_genres: list
) -> str:
    """
    Generate explanation for why a book was recommended
    
    Args:
        user_ratings: List of user's previous ratings
        recommended_book: The recommended book information
        user_genres: List of genres the user has rated highly
        
    Returns:
        Explanation text
    """
    prompt = f"""Explain why this book was recommended to the user in a friendly, conversational way.

User's reading preferences:
- Genres they like: {', '.join(user_genres) if user_genres else 'Various genres'}
- Books they've rated highly: {len([r for r in user_ratings if r.get('rating', 0) >= 4])} books

Recommended book:
- Title: {recommended_book.get('title', 'Unknown')}
- Author: {recommended_book.get('author', 'Unknown')}
- Genre: {recommended_book.get('genre', 'Unknown')}
- Description: {recommended_book.get('description', '')[:200]}

Provide a friendly 2-3 sentence explanation of why this book matches their interests.
"""

    try:
        response = openai.ChatCompletion.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o"),
            messages=[
                {"role": "system", "content": "You are a friendly book recommendation assistant."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150,
            temperature=0.8
        )
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        # Fallback explanation
        return f"We think you'll enjoy '{recommended_book.get('title', 'this book')}' because it's in the {recommended_book.get('genre', '')} genre, which aligns with your reading preferences. The story and themes should resonate with books you've enjoyed in the past."


