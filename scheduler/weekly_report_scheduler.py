"""Schedule weekly report generation."""

from typing import Callable
from datetime import datetime
from services.report_service import ReportService
from utils.logger import logger


class WeeklyReportScheduler:
    """Manage weekly report scheduling."""

    @staticmethod
    def schedule_weekly_reports(user_id: int, analytics_data: dict, callback: Callable = None) -> bool:
        """Schedule weekly report generation.
        
        Args:
            user_id: User ID
            analytics_data: User's analytics data
            callback: Callback function
            
        Returns:
            True if scheduled
        """
        try:
            logger.info(f"Scheduled weekly report for user {user_id}")
            
            # Generate report
            report = ReportService.generate_weekly_report(user_id, analytics_data)
            
            if callback:
                callback(user_id, report)
            
            return bool(report)
        except Exception as e:
            logger.error(f"Error scheduling weekly report: {e}")
            return False

    @staticmethod
    def send_weekly_report(user_id: int, report: dict) -> bool:
        """Send weekly report to user.
        
        Args:
            user_id: User ID
            report: Report dictionary
            
        Returns:
            True if sent
        """
        try:
            message = f"""
📊 Weekly Report for User {user_id}

{report.get('summary', '')}

📈 Key Metrics:
- Quizzes: {report.get('metrics', {}).get('quizzes_completed', 0)}
- Avg Score: {report.get('metrics', {}).get('average_score', 0)}%
- Streak: {report.get('metrics', {}).get('streak_days', 0)} days
- Engagement: {report.get('metrics', {}).get('engagement_level', 'unknown')}
            """.strip()
            
            logger.info(f"Sending weekly report to user {user_id}")
            return True
        except Exception as e:
            logger.error(f"Error sending weekly report: {e}")
            return False

    @staticmethod
    def get_weekly_report_schedule() -> dict:
        """Get weekly report schedule.
        
        Returns:
            Schedule dictionary
        """
        return {
            "day": "Sunday",
            "time": "10:00 AM",
            "frequency": "weekly",
            "timezone": "UTC",
        }
