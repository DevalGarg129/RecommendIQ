"""Coordinate recommendation generation."""

from typing import Dict, List, Any
from recommendation.recommendation_engine import RecommendationEngine
from recommendation.roadmap_generator import RoadmapGenerator
from utils.logger import logger


class RecommendationService:
    """Coordinate recommendation operations."""

    def __init__(self):
        """Initialize service with engine."""
        self.engine = RecommendationEngine()

    def get_recommendations(self, user_id: int, analytics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Get personalized recommendations.
        
        Args:
            user_id: User ID
            analytics_data: Analytics metrics
            
        Returns:
            Recommendation dictionary
        """
        try:
            return self.engine.recommend(user_id, analytics_data)
        except Exception as e:
            logger.error(f"Error getting recommendations: {e}")
            return {}

    def get_roadmap(self, user_id: int, analytics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Get learning roadmap.
        
        Args:
            user_id: User ID
            analytics_data: Analytics metrics
            
        Returns:
            Roadmap dictionary
        """
        try:
            return RoadmapGenerator.generate_roadmap(user_id, analytics_data)
        except Exception as e:
            logger.error(f"Error generating roadmap: {e}")
            return {}

    def get_topic_recommendations(self, user_id: int, topic: str, performance: float) -> Dict[str, Any]:
        """Get topic-specific recommendations.
        
        Args:
            user_id: User ID
            topic: Topic name
            performance: Performance score
            
        Returns:
            Topic recommendations dictionary
        """
        try:
            return self.engine.recommend_topic_specific(user_id, topic, performance)
        except Exception as e:
            logger.error(f"Error getting topic recommendations: {e}")
            return {}
