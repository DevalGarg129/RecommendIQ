"""Coordinate analytics tracking across modules."""

from typing import Dict, List, Any
from analytics.engagement_tracker import EngagementTracker
from analytics.consistency_tracker import ConsistencyTracker
from analytics.progression_tracker import ProgressionTracker
from analytics.burnout_detector import BurnoutDetector
from analytics.learning_style_detector import LearningStyleDetector
from analytics.weak_topic_detector import WeakTopicDetector
from utils.logger import logger


class AnalyticsService:
    """Coordinate analytics operations."""

    @staticmethod
    def get_user_analytics(user_id: int, activity_logs: List[Dict], quiz_history: List[Dict]) -> Dict[str, Any]:
        """Get complete analytics for user.
        
        Args:
            user_id: User ID
            activity_logs: List of activity records
            quiz_history: List of quiz records
            
        Returns:
            Dictionary with complete analytics
        """
        try:
            scores = [q.get("score", 0) for q in quiz_history]
            
            engagement = EngagementTracker.track_engagement(user_id, activity_logs)
            consistency = ConsistencyTracker.track_consistency(user_id, activity_logs)
            progression = ProgressionTracker.track_progression(user_id, scores)
            burnout = BurnoutDetector.detect_burnout(user_id, activity_logs)
            
            analytics_data = {
                user_id: user_id,
                **engagement,
                **consistency,
                **progression,
            }
            
            learning_style = LearningStyleDetector.detect_learning_style(user_id, analytics_data)
            weak_topics = WeakTopicDetector.detect_weak_topics(user_id, quiz_history)
            
            return {
                "analytics": analytics_data,
                "burnout_analysis": burnout,
                "learning_style": learning_style,
                "weak_topics": weak_topics.get("weak_topics", []),
                "strong_topics": weak_topics.get("strong_topics", []),
            }
        except Exception as e:
            logger.error(f"Error getting analytics: {e}")
            return {}

    @staticmethod
    def track_activity(user_id: int, activity_type: str, data: Dict = None) -> bool:
        """Track user activity.
        
        Args:
            user_id: User ID
            activity_type: Type of activity
            data: Additional data
            
        Returns:
            True if successful
        """
        return EngagementTracker.log_activity(user_id, activity_type, data)

    @staticmethod
    def get_burnout_status(user_id: int, activity_logs: List[Dict]) -> Dict[str, Any]:
        """Get burnout analysis.
        
        Args:
            user_id: User ID
            activity_logs: List of activity records
            
        Returns:
            Burnout analysis dictionary
        """
        return BurnoutDetector.detect_burnout(user_id, activity_logs)
