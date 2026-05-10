"""Quiz timer management."""

from datetime import datetime, timedelta
from typing import Dict, Any
from utils.logger import logger
from config import QUIZ_TIMEOUT_SECONDS


class QuizTimer:
    """Manage quiz timing."""

    @staticmethod
    def create_timer(duration_seconds: int = QUIZ_TIMEOUT_SECONDS) -> Dict[str, Any]:
        """Create a quiz timer.
        
        Args:
            duration_seconds: Quiz duration in seconds
            
        Returns:
            Timer dictionary
        """
        return {
            "started_at": datetime.now().isoformat(),
            "duration_seconds": duration_seconds,
            "status": "active",
        }

    @staticmethod
    def get_time_remaining(timer: Dict[str, Any]) -> int:
        """Get remaining time for quiz.
        
        Args:
            timer: Timer dictionary
            
        Returns:
            Remaining time in seconds
        """
        try:
            started_at = datetime.fromisoformat(timer["started_at"])
            elapsed = (datetime.now() - started_at).total_seconds()
            duration = timer["duration_seconds"]
            remaining = max(0, int(duration - elapsed))
            return remaining
        except Exception as e:
            logger.error(f"Error calculating time remaining: {e}")
            return 0

    @staticmethod
    def is_time_expired(timer: Dict[str, Any]) -> bool:
        """Check if quiz time has expired.
        
        Args:
            timer: Timer dictionary
            
        Returns:
            True if time expired
        """
        return QuizTimer.get_time_remaining(timer) <= 0

    @staticmethod
    def get_elapsed_time(timer: Dict[str, Any]) -> int:
        """Get elapsed time for quiz.
        
        Args:
            timer: Timer dictionary
            
        Returns:
            Elapsed time in seconds
        """
        try:
            started_at = datetime.fromisoformat(timer["started_at"])
            elapsed = (datetime.now() - started_at).total_seconds()
            return int(elapsed)
        except Exception as e:
            logger.error(f"Error calculating elapsed time: {e}")
            return 0

    @staticmethod
    def format_time(seconds: int) -> str:
        """Format seconds into readable time.
        
        Args:
            seconds: Duration in seconds
            
        Returns:
            Formatted time string
        """
        minutes = seconds // 60
        secs = seconds % 60
        return f"{minutes}:{secs:02d}"

    @staticmethod
    def get_time_warning(timer: Dict[str, Any]) -> str:
        """Get warning message if time is running out.
        
        Args:
            timer: Timer dictionary
            
        Returns:
            Warning message or empty string
        """
        remaining = QuizTimer.get_time_remaining(timer)
        
        if remaining <= 0:
            return "⏰ Time's up!"
        elif remaining <= 60:
            return f"⚠️  Only {remaining}s remaining!"
        elif remaining <= 300:  # 5 minutes
            return f"⏱️  {QuizTimer.format_time(remaining)} left"
        
        return ""
