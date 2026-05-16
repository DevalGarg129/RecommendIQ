"""Recommendation service wrapper."""

from typing import Dict, Any
from utils.logger import logger
from recommendation.recommendation_engine import RecommendationEngine
from recommendation.roadmap_generator import RoadmapGenerator


class RecommendationService:
    """Support recommendation and roadmap operations."""

    def __init__(self):
        try:
            self.engine = RecommendationEngine()
        except Exception as e:
            logger.error(f"Unable to initialize recommendation engine: {e}")
            self.engine = None

    def get_recommendations(
        self, user_id: int, analytics_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Return recommendations for a user."""
        try:
            if not self.engine:
                logger.error("Recommendation engine unavailable")
                return {}

            return self.engine.recommend(user_id, analytics_data)
        except Exception as e:
            logger.error(f"Error fetching recommendations: {e}")
            return {}

    def get_roadmap(
        self, user_id: int, analytics_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Return a personalized learning roadmap."""
        try:
            return RoadmapGenerator.generate_roadmap(user_id, analytics_data)
        except Exception as e:
            logger.error(f"Error generating roadmap: {e}")
            return {}

