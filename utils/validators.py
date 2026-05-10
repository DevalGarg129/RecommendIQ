"""Data validation utilities."""

import re
from typing import Dict, List, Any


def is_valid_email(email: str) -> bool:
    """Validate email format.
    
    Args:
        email: Email address to validate
        
    Returns:
        True if valid, False otherwise
    """
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))


def is_valid_user_id(user_id: int) -> bool:
    """Validate user ID.
    
    Args:
        user_id: User ID to validate
        
    Returns:
        True if valid, False otherwise
    """
    return isinstance(user_id, int) and user_id > 0


def is_valid_quiz_answer(answer: str) -> bool:
    """Validate quiz answer format.
    
    Args:
        answer: Answer to validate
        
    Returns:
        True if valid, False otherwise
    """
    return isinstance(answer, str) and len(answer.strip()) > 0


def is_valid_score(score: float) -> bool:
    """Validate quiz score.
    
    Args:
        score: Score to validate
        
    Returns:
        True if valid (0-100), False otherwise
    """
    return isinstance(score, (int, float)) and 0 <= score <= 100


def is_valid_grade(grade: str) -> bool:
    """Validate grade.
    
    Args:
        grade: Grade letter (A-E)
        
    Returns:
        True if valid, False otherwise
    """
    return grade in ["A", "B", "C", "D", "E"]


def validate_user_data(user_data: Dict[str, Any]) -> bool:
    """Validate user profile data.
    
    Args:
        user_data: User data dictionary
        
    Returns:
        True if valid, False otherwise
    """
    required_fields = ["user_id", "name"]
    return all(field in user_data for field in required_fields)


def validate_quiz_data(quiz_data: Dict[str, Any]) -> bool:
    """Validate quiz data structure.
    
    Args:
        quiz_data: Quiz data dictionary
        
    Returns:
        True if valid, False otherwise
    """
    required_fields = ["quiz_id", "topic", "questions"]
    return all(field in quiz_data for field in required_fields)


def validate_recommendation_structure(recommendation: Dict[str, Any]) -> bool:
    """Validate recommendation structure.
    
    Args:
        recommendation: Recommendation dictionary
        
    Returns:
        True if valid, False otherwise
    """
    required_fields = ["user_id", "tier", "resources"]
    return all(field in recommendation for field in required_fields)
