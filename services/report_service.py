"""Generate analytics reports."""

from typing import Dict, List, Any
from datetime import datetime
from utils.json_manager import JSONManager
from utils.helpers import generate_report_summary
from utils.logger import logger
from config import REPORTS_DB, QUIZ_HISTORY_DB


class ReportService:
    """Generate user reports."""

    @staticmethod
    def generate_weekly_report(user_id: int, analytics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate weekly report.
        
        Args:
            user_id: User ID
            analytics_data: Analytics data
            
        Returns:
            Weekly report dictionary
        """
        try:
            report = {
                "user_id": user_id,
                "report_type": "weekly",
                "generated_at": datetime.now().isoformat(),
                "summary": generate_report_summary(analytics_data),
                "metrics": {
                    "quizzes_completed": analytics_data.get("attempts_per_week", 0),
                    "average_score": analytics_data.get("average_score", 0),
                    "streak_days": analytics_data.get("active_days", 0),
                    "engagement_level": analytics_data.get("learning_frequency", "low"),
                },
                "weak_topics": analytics_data.get("weak_topics", []),
                "recommendations": analytics_data.get("recommendations", []),
            }
            
            ReportService._save_report(report)
            return report
        except Exception as e:
            logger.error(f"Error generating report: {e}")
            return {}

    @staticmethod
    def get_user_reports(user_id: int, limit: int = 5) -> List[Dict[str, Any]]:
        """Get user's reports.
        
        Args:
            user_id: User ID
            limit: Maximum number of reports
            
        Returns:
            List of reports
        """
        try:
            reports = JSONManager.read_json(REPORTS_DB)
            if not isinstance(reports, list):
                return []
            
            user_reports = [r for r in reports if r.get("user_id") == user_id]
            return user_reports[-limit:]
        except Exception as e:
            logger.error(f"Error getting reports: {e}")
            return []

    @staticmethod
    def _save_report(report: Dict[str, Any]) -> bool:
        """Save report to database.
        
        Args:
            report: Report dictionary
            
        Returns:
            True if successful
        """
        try:
            reports = JSONManager.read_json(REPORTS_DB)
            if not isinstance(reports, list):
                reports = []
            
            reports.append(report)
            return JSONManager.write_json(REPORTS_DB, reports)
        except Exception as e:
            logger.error(f"Error saving report: {e}")
            return False
