"""General purpose helper functions."""

from datetime import datetime, timedelta
from typing import Dict, List, Any
import statistics


def calculate_percentage(score: int, total: int) -> float:
    """Calculate percentage from score.
    
    Args:
        score: Actual score
        total: Total possible score
        
    Returns:
        Percentage as float
    """
    if total == 0:
        return 0.0
    return round((score / total) * 100, 2)


def score_to_grade(percentage: float) -> str:
    """Convert percentage score to letter grade.
    
    Args:
        percentage: Percentage score (0-100)
        
    Returns:
        Letter grade (A-E)
    """
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "E"


def calculate_average(values: List[float]) -> float:
    """Calculate average of values.
    
    Args:
        values: List of numeric values
        
    Returns:
        Average value
    """
    if not values:
        return 0.0
    return round(statistics.mean(values), 2)


def calculate_trend(values: List[float]) -> str:
    """Determine trend from list of values.
    
    Args:
        values: List of numeric values in chronological order
        
    Returns:
        Trend: 'improving', 'decreasing', or 'plateau'
    """
    if len(values) < 2:
        return "plateau"
    
    differences = [values[i+1] - values[i] for i in range(len(values)-1)]
    avg_diff = statistics.mean(differences) if differences else 0
    
    threshold = 5.0  # 5% change threshold
    if avg_diff > threshold:
        return "improving"
    elif avg_diff < -threshold:
        return "decreasing"
    else:
        return "plateau"


def format_time_duration(seconds: int) -> str:
    """Format seconds into readable time duration.
    
    Args:
        seconds: Duration in seconds
        
    Returns:
        Formatted string (e.g., "5 min 30 sec")
    """
    mins, secs = divmod(seconds, 60)
    return f"{mins}m {secs}s"


def get_days_since(date_str: str) -> int:
    """Calculate days since a date.
    
    Args:
        date_str: Date string in ISO format
        
    Returns:
        Number of days
    """
    try:
        past_date = datetime.fromisoformat(date_str)
        return (datetime.now() - past_date).days
    except:
        return 0


def generate_report_summary(analytics_data: Dict[str, Any]) -> str:
    """Generate a summary text from analytics data.
    
    Args:
        analytics_data: Dictionary of analytics metrics
        
    Returns:
        Formatted summary string
    """
    summary = []
    summary.append("📊 Your Weekly Summary:")
    
    if "quizzes_completed" in analytics_data:
        summary.append(f"✅ Quizzes Completed: {analytics_data['quizzes_completed']}")
    
    if "average_score" in analytics_data:
        summary.append(f"⭐ Average Score: {analytics_data['average_score']}%")
    
    if "streak_days" in analytics_data:
        summary.append(f"🔥 Current Streak: {analytics_data['streak_days']} days")
    
    if "weak_topics" in analytics_data:
        topics = ", ".join(analytics_data["weak_topics"][:3])
        summary.append(f"⚠️  Focus Areas: {topics}")
    
    return "\n".join(summary)


def chunk_list(lst: List, chunk_size: int) -> List[List]:
    """Split list into chunks.
    
    Args:
        lst: List to chunk
        chunk_size: Size of each chunk
        
    Returns:
        List of chunks
    """
    return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]
