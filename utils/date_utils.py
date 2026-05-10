"""Date and time utilities."""

from datetime import datetime, timedelta, date
from typing import List, Tuple


def get_today() -> str:
    """Get today's date in ISO format.
    
    Returns:
        ISO format date string
    """
    return date.today().isoformat()


def get_now() -> str:
    """Get current datetime in ISO format.
    
    Returns:
        ISO format datetime string
    """
    return datetime.now().isoformat()


def get_week_ago() -> str:
    """Get date from 7 days ago.
    
    Returns:
        ISO format date string
    """
    return (date.today() - timedelta(days=7)).isoformat()


def get_month_ago() -> str:
    """Get date from 30 days ago.
    
    Returns:
        ISO format date string
    """
    return (date.today() - timedelta(days=30)).isoformat()


def get_week_range() -> Tuple[str, str]:
    """Get current week start and end dates.
    
    Returns:
        Tuple of (start_date, end_date) in ISO format
    """
    today = date.today()
    start = today - timedelta(days=today.weekday())
    end = start + timedelta(days=6)
    return start.isoformat(), end.isoformat()


def get_month_range() -> Tuple[str, str]:
    """Get current month start and end dates.
    
    Returns:
        Tuple of (start_date, end_date) in ISO format
    """
    today = date.today()
    start = today.replace(day=1)
    if today.month == 12:
        end = start.replace(year=start.year + 1, month=1) - timedelta(days=1)
    else:
        end = start.replace(month=start.month + 1) - timedelta(days=1)
    return start.isoformat(), end.isoformat()


def parse_iso_date(date_str: str) -> date:
    """Parse ISO format date string.
    
    Args:
        date_str: ISO format date string
        
    Returns:
        date object
    """
    try:
        return datetime.fromisoformat(date_str).date()
    except:
        return date.today()


def days_between(date1_str: str, date2_str: str) -> int:
    """Calculate days between two ISO format dates.
    
    Args:
        date1_str: First ISO format date
        date2_str: Second ISO format date
        
    Returns:
        Number of days
    """
    try:
        d1 = parse_iso_date(date1_str)
        d2 = parse_iso_date(date2_str)
        return abs((d2 - d1).days)
    except:
        return 0


def is_same_week(date1_str: str, date2_str: str) -> bool:
    """Check if two dates are in the same week.
    
    Args:
        date1_str: First ISO format date
        date2_str: Second ISO format date
        
    Returns:
        True if in same week, False otherwise
    """
    try:
        d1 = parse_iso_date(date1_str)
        d2 = parse_iso_date(date2_str)
        return d1.isocalendar()[1] == d2.isocalendar()[1]
    except:
        return False


def get_day_name(date_str: str) -> str:
    """Get day name from ISO format date.
    
    Args:
        date_str: ISO format date string
        
    Returns:
        Day name (Monday, Tuesday, etc.)
    """
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    try:
        d = parse_iso_date(date_str)
        return days[d.weekday()]
    except:
        return "Unknown"
