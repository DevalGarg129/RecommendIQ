"""Track user learning consistency."""

from typing import Dict, List, Any
from datetime import datetime, timedelta
from collections import Counter
from utils.logger import logger


class ConsistencyTracker:
    """Track consistency in learning patterns."""

    @staticmethod
    def track_consistency(user_id: int, activity_logs: List[Dict]) -> Dict[str, Any]:
        """Calculate consistency metrics.
        
        Args:
            user_id: User ID
            activity_logs: List of activity records
            
        Returns:
            Dictionary with consistency metrics
        """
        metrics = {
            "user_id": user_id,
            "engagement_regularity": 0.0,
            "consistency_score": 0.0,
            "learning_frequency": "low",
        }
        
        if not activity_logs:
            return metrics
        
        # Calculate engagement regularity (std dev of daily attempts)
        week_ago = datetime.now() - timedelta(days=7)
        recent_logs = [
            log for log in activity_logs
            if datetime.fromisoformat(log.get("timestamp", "")) > week_ago
        ]
        
        if not recent_logs:
            return metrics
        
        # Count attempts per day
        daily_counts = Counter()
        for log in recent_logs:
            date = log.get("timestamp", "").split("T")[0]
            if date:
                daily_counts[date] += 1
        
        if not daily_counts:
            return metrics
        
        # Calculate regularity (lower std dev = more consistent)
        counts = list(daily_counts.values())
        avg_daily = sum(counts) / len(counts)
        
        # Consistency score: 0-100 (higher is better)
        if avg_daily > 0:
            variance = sum((c - avg_daily) ** 2 for c in counts) / len(counts)
            consistency = min(100, 100 / (1 + (variance ** 0.5)))
            metrics["consistency_score"] = round(consistency, 2)
        
        metrics["engagement_regularity"] = round(avg_daily, 2)
        
        # Classify learning frequency
        if avg_daily >= 2.5:
            metrics["learning_frequency"] = "high"
        elif avg_daily >= 1.5:
            metrics["learning_frequency"] = "moderate"
        else:
            metrics["learning_frequency"] = "low"
        
        return metrics

    @staticmethod
    def calculate_streak(activity_logs: List[Dict]) -> int:
        """Calculate current learning streak in days.
        
        Args:
            activity_logs: List of activity records
            
        Returns:
            Number of consecutive days with activity
        """
        try:
            if not activity_logs:
                return 0
            
            # Get unique dates of activities
            dates = set()
            for log in activity_logs:
                date_str = log.get("timestamp", "").split("T")[0]
                if date_str:
                    try:
                        dates.add(datetime.fromisoformat(date_str).date())
                    except:
                        pass
            
            if not dates:
                return 0
            
            # Sort dates and calculate streak
            sorted_dates = sorted(dates, reverse=True)
            streak = 1
            today = datetime.now().date()
            
            # Check if there's activity today or yesterday
            if sorted_dates[0] < (today - timedelta(days=1)):
                return 0
            
            # Count consecutive days
            for i in range(len(sorted_dates) - 1):
                if (sorted_dates[i] - sorted_dates[i + 1]).days == 1:
                    streak += 1
                else:
                    break
            
            return streak
        except Exception as e:
            logger.error(f"Error calculating streak: {e}")
            return 0
