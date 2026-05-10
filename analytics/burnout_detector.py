"""Detect user burnout and engagement issues."""

from typing import Dict, List, Any
from datetime import datetime, timedelta
from utils.logger import logger
from config import BURNOUT_ENGAGEMENT_THRESHOLD


class BurnoutDetector:
    """Detect signs of burnout and overload."""

    @staticmethod
    def detect_burnout(user_id: int, activity_logs: List[Dict]) -> Dict[str, Any]:
        """Analyze engagement drop and detect burnout risk.
        
        Args:
            user_id: User ID
            activity_logs: List of activity records
            
        Returns:
            Dictionary with burnout analysis
        """
        analysis = {
            "user_id": user_id,
            "burnout_risk": False,
            "risk_level": "none",
            "indicators": [],
        }
        
        if not activity_logs:
            return analysis
        
        # Get activities from last 2 weeks and previous 2 weeks
        now = datetime.now()
        two_weeks_ago = now - timedelta(days=14)
        four_weeks_ago = now - timedelta(days=28)
        
        recent_logs = [
            log for log in activity_logs
            if datetime.fromisoformat(log.get("timestamp", "")) > two_weeks_ago
        ]
        previous_logs = [
            log for log in activity_logs
            if four_weeks_ago < datetime.fromisoformat(log.get("timestamp", "")) <= two_weeks_ago
        ]
        
        # Compare activity levels
        recent_count = len(recent_logs)
        previous_count = len(previous_logs)
        
        if previous_count > 0:
            engagement_drop = (previous_count - recent_count) / previous_count
        else:
            engagement_drop = 0
        
        # Detect burnout indicators
        if engagement_drop > 0.5:  # 50% drop
            analysis["indicators"].append("Significant engagement drop")
        
        if recent_count < BURNOUT_ENGAGEMENT_THRESHOLD:  # Less than threshold
            analysis["indicators"].append("Below minimum engagement threshold")
        
        # Check for repeated failures
        recent_failures = len([l for l in recent_logs if l.get("data", {}).get("passed", True) == False])
        if recent_failures > (recent_count * 0.5):  # More than 50% failures
            analysis["indicators"].append("High failure rate")
        
        # Check for no activity in last 3 days
        three_days_ago = now - timedelta(days=3)
        recent_activities = [
            log for log in activity_logs
            if datetime.fromisoformat(log.get("timestamp", "")) > three_days_ago
        ]
        if not recent_activities:
            analysis["indicators"].append("No activity in 3 days")
        
        # Determine risk level
        if len(analysis["indicators"]) >= 3:
            analysis["risk_level"] = "high"
            analysis["burnout_risk"] = True
        elif len(analysis["indicators"]) >= 2:
            analysis["risk_level"] = "moderate"
            analysis["burnout_risk"] = True
        elif len(analysis["indicators"]) >= 1:
            analysis["risk_level"] = "low"
        
        return analysis

    @staticmethod
    def suggest_interventions(burnout_analysis: Dict[str, Any]) -> List[str]:
        """Suggest interventions based on burnout analysis.
        
        Args:
            burnout_analysis: Burnout analysis dictionary
            
        Returns:
            List of suggested interventions
        """
        suggestions = []
        
        if "Significant engagement drop" in burnout_analysis.get("indicators", []):
            suggestions.append("Try shorter, more focused study sessions")
        
        if "High failure rate" in burnout_analysis.get("indicators", []):
            suggestions.append("Review foundational concepts before advanced topics")
        
        if "No activity in 3 days" in burnout_analysis.get("indicators", []):
            suggestions.append("Take a break and come back refreshed!")
        
        if not suggestions:
            suggestions.append("Keep up the great work!")
        
        return suggestions
