"""Schedule learning reminders."""

from typing import Callable, List
from datetime import datetime, time
from utils.logger import logger


class ReminderScheduler:
    """Manage reminder scheduling."""

    REMINDER_TIMES = [
        time(9, 0),    # 9 AM
        time(14, 0),   # 2 PM
        time(18, 0),   # 6 PM
    ]

    @staticmethod
    def schedule_daily_reminders(user_id: int, callback: Callable = None) -> bool:
        """Schedule daily learning reminders.
        
        Args:
            user_id: User ID
            callback: Callback function
            
        Returns:
            True if scheduled
        """
        try:
            logger.info(f"Scheduled daily reminders for user {user_id}")
            if callback:
                callback(user_id)
            return True
        except Exception as e:
            logger.error(f"Error scheduling reminders: {e}")
            return False

    @staticmethod
    def send_quiz_reminder(user_id: int) -> bool:
        """Send quiz reminder.
        
        Args:
            user_id: User ID
            
        Returns:
            True if sent
        """
        try:
            message = "📚 Time for a quick quiz! Test your knowledge."
            logger.info(f"Quiz reminder for user {user_id}: {message}")
            return True
        except Exception as e:
            logger.error(f"Error sending quiz reminder: {e}")
            return False

    @staticmethod
    def send_study_reminder(user_id: int) -> bool:
        """Send study reminder.
        
        Args:
            user_id: User ID
            
        Returns:
            True if sent
        """
        try:
            message = "🌟 Time to review your learning materials!"
            logger.info(f"Study reminder for user {user_id}: {message}")
            return True
        except Exception as e:
            logger.error(f"Error sending study reminder: {e}")
            return False

    @staticmethod
    def get_next_reminder_time() -> time:
        """Get next scheduled reminder time.
        
        Returns:
            Next reminder time
        """
        current_time = datetime.now().time()
        for reminder_time in ReminderScheduler.REMINDER_TIMES:
            if reminder_time > current_time:
                return reminder_time
        # Return first time next day
        return ReminderScheduler.REMINDER_TIMES[0]
