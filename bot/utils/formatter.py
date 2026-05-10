"""Format messages for Telegram."""

from typing import Dict, List, Any


def format_message(text: str) -> str:
    """Format text message.
    
    Args:
        text: Raw text
        
    Returns:
        Formatted text
    """
    return text.strip()


def format_quiz_question(question: Dict[str, Any]) -> str:
    """Format quiz question for display.
    
    Args:
        question: Question dictionary
        
    Returns:
        Formatted question string
    """
    text = f"""
📊 {question.get('text', 'Question')}

Options:
    """.strip()
    
    for i, option in enumerate(question.get('options', []), 1):
        text += f"\n{i}. {option}"
    
    return text


def format_recommendation(recommendation: Dict[str, Any]) -> str:
    """Format recommendation for display.
    
    Args:
        recommendation: Recommendation dictionary
        
    Returns:
        Formatted recommendation string
    """
    text = f"""
🌟 Personalized Recommendation

Tier: {recommendation.get('tier', 'Unknown')}
Grade: {recommendation.get('predicted_grade', 'C')}
Confidence: {recommendation.get('confidence', 0):.1%}

Recommended Resources:
    """.strip()
    
    for i, resource in enumerate(recommendation.get('resources', []), 1):
        text += f"\n{i}. {resource.get('title', 'Resource')}"
    
    return text


def format_statistics(stats: Dict[str, Any]) -> str:
    """Format statistics for display.
    
    Args:
        stats: Statistics dictionary
        
    Returns:
        Formatted statistics string
    """
    text = f"""
📊 Your Statistics

Total Quizzes: {stats.get('total_quizzes', 0)}
Average Score: {stats.get('average_score', 0):.1f}%
Highest Score: {stats.get('highest_score', 0)}%
Lowest Score: {stats.get('lowest_score', 0)}%
    """.strip()
    
    return text


def format_error_message(error: Exception) -> str:
    """Format error message.
    
    Args:
        error: Exception
        
    Returns:
        User-friendly error message
    """
    return f"""
❌ An error occurred

Please try again later or contact support.
Error: {str(error)[:50]}
    """.strip()
