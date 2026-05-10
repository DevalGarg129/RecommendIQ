"""Track user engagement metrics."""

from typing import Dict, List, Any
from datetime import datetime, timedelta
from utils.json_manager import JSONManager
from utils.logger import logger
from config import ACTIVITY_LOGS_DB


class EngagementTracker:
    """Track user engagement patterns."""

    @staticmethod
    def track_engagement(user_id: int, activity_logs: List[Dict]) -> Dict[str, Any]:
        """Calculate engagement metrics.
        
        Args:
            user_id: User ID
            activity_logs: List of activity records
            
        Returns:
            Dictionary with engagement metrics
        """
        metrics = {
            "user_id": user_id,
            "attempts_per_week": 0,
            "retry_rate": 0.0,
            "active_days": 0,
        }
        
        if not activity_logs:
            return metrics
        
        # Filter last 7 days
        week_ago = datetime.now() - timedelta(days=7)
        recent_logs = [
            log for log in activity_logs
            if datetime.fromisoformat(log.get("timestamp", "")) > week_ago
        ]
        
        # Count attempts per week
        metrics["attempts_per_week"] = len(recent_logs)
        
        # Calculate retry rate (retakes / total attempts)
        retakes = len([l for l in recent_logs if l.get("is_retry", False)])
        metrics["retry_rate"] = round(retakes / len(recent_logs), 2) if recent_logs else 0.0
        
        # Count active days
        active_dates = set()
        for log in recent_logs:
            date = log.get("timestamp", "").split("T")[0]
            if date:
                active_dates.add(date)
        metrics["active_days"] = len(active_dates)
        
        return metrics

    @staticmethod
    def log_activity(user_id: int, activity_type: str, data: Dict = None) -> bool:
        """Log user activity.
        
        Args:
            user_id: User ID
            activity_type: Type of activity (quiz_attempt, quiz_retry, etc.)
            data: Additional activity data
            
        Returns:
            True if logged successfully
        """
        try:
            activity_log = {
                "user_id": user_id,
                "activity_type": activity_type,
                "timestamp": datetime.now().isoformat(),
                "data": data or {},
            }
            
            logs = JSONManager.read_json(ACTIVITY_LOGS_DB)
            if not isinstance(logs, list):
                logs = []
            
            logs.append(activity_log)
            return JSONManager.write_json(ACTIVITY_LOGS_DB, logs)
        except Exception as e:
            logger.error(f"Error logging activity: {e}")
            return False

    @staticmethod
    def get_user_activity_logs(user_id: int) -> List[Dict]:
        """Get all activity logs for a user.
        
        Args:
            user_id: User ID
            
        Returns:
            List of activity logs
        """
        try:
            logs = JSONManager.read_json(ACTIVITY_LOGS_DB)
            if not isinstance(logs, list):
                return []
            
            return [log for log in logs if log.get("user_id") == user_id]
        except Exception as e:
            logger.error(f"Error retrieving activity logs: {e}")
            return []
