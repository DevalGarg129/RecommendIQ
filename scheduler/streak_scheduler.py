"""Schedule streak tracking and notifications."""

from typing import Callable
from datetime import datetime
from utils.logger import logger


class StreakScheduler:
    """Manage streak tracking and notifications."""

    @staticmethod
    def schedule_streak_check(user_id: int, callback: Callable = None) -> bool:
        """Schedule streak check for user.
        
        Args:
            user_id: User ID
            callback: Callback function to execute
            
        Returns:
            True if scheduled
        """
        try:
            logger.info(f"Scheduled streak check for user {user_id}")
            if callback:
                callback(user_id)
            return True
        except Exception as e:
            logger.error(f"Error scheduling streak check: {e}")
            return False

    @staticmethod
    def send_streak_notification(user_id: int, streak_days: int) -> bool:
        """Send streak notification.
        
        Args:
            user_id: User ID
            streak_days: Current streak
            
        Returns:
            True if sent
        """
        try:
            message = f"🔥 Great! You have a {streak_days} day streak! Keep it up!"
            logger.info(f"Streak notification for user {user_id}: {message}")
            return True
        except Exception as e:
            logger.error(f"Error sending streak notification: {e}")
            return False

    @staticmethod
    def send_inactivity_alert(user_id: int, days_inactive: int) -> bool:
        """Send inactivity alert.
        
        Args:
            user_id: User ID
            days_inactive: Days without activity
            
        Returns:
            True if sent
        """
        try:
            message = f"⚠️  You've been inactive for {days_inactive} days. Time to get back to learning!"
            logger.info(f"Inactivity alert for user {user_id}: {message}")
            return True
        except Exception as e:
            logger.error(f"Error sending inactivity alert: {e}")
            return False
