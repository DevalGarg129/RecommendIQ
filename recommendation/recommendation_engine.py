"""Main recommendation engine orchestrator."""

from typing import Dict, List, Any
from utils.json_manager import JSONManager
from utils.logger import logger
from ml.predict import Predictor
from recommendation.tier_mapper import TierMapper
from recommendation.resource_selector import ResourceSelector
from recommendation.cold_start_handler import ColdStartHandler
from config import RECOMMENDATIONS_DB, MIN_QUIZZES_FOR_PERSONALIZATION


class RecommendationEngine:
    """Main recommendation engine."""

    def __init__(self):
        """Initialize engine with components."""
        self.predictor = Predictor()
        self.tier_mapper = TierMapper()
        self.resource_selector = ResourceSelector()
        self.cold_start_handler = ColdStartHandler()

    def recommend(self, user_id: int, analytics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate recommendations for user.
        
        Args:
            user_id: User ID
            analytics_data: Dictionary with analytics metrics
            
        Returns:
            Dictionary with recommendations
        """
        try:
            quizzes_completed = analytics_data.get("quizzes_completed", 0)
            
            # Check cold-start condition
            if quizzes_completed < MIN_QUIZZES_FOR_PERSONALIZATION:
                return self.cold_start_handler.handle_cold_start(user_id)
            
            # Generate prediction
            grade, confidence, probabilities = self.predictor.predict_with_analytics(
                analytics_data
            )
            
            # Map grade to tier
            tier = self.tier_mapper.grade_to_tier(grade)
            
            # Select resources
            resources = self.resource_selector.select_resources(tier)
            
            recommendation = {
                "user_id": user_id,
                "predicted_grade": grade,
                "confidence": confidence,
                "tier": tier,
                "resources": resources,
                "generated_at": __import__("datetime").datetime.now().isoformat(),
            }
            
            # Save recommendation
            self._save_recommendation(recommendation)
            
            return recommendation
        except Exception as e:
            logger.error(f"Error generating recommendation: {e}")
            return {}

    def recommend_topic_specific(
        self, user_id: int, topic: str, performance: float
    ) -> Dict[str, Any]:
        """Generate topic-specific recommendations.
        
        Args:
            user_id: User ID
            topic: Topic name
            performance: Performance score for topic
            
        Returns:
            Dictionary with topic recommendations
        """
        try:
            tier = self.tier_mapper.score_to_tier(performance)
            resources = self.resource_selector.select_resources_for_topic(topic, tier)
            
            return {
                "user_id": user_id,
                "topic": topic,
                "tier": tier,
                "performance": performance,
                "resources": resources,
            }
        except Exception as e:
            logger.error(f"Error generating topic recommendations: {e}")
            return {}

    def _save_recommendation(self, recommendation: Dict[str, Any]) -> bool:
        """Save recommendation to database.
        
        Args:
            recommendation: Recommendation dictionary
            
        Returns:
            True if successful
        """
        try:
            recommendations = JSONManager.read_json(RECOMMENDATIONS_DB)
            if not isinstance(recommendations, list):
                recommendations = []
            recommendations.append(recommendation)
            return JSONManager.write_json(RECOMMENDATIONS_DB, recommendations)
        except Exception as e:
            logger.error(f"Error saving recommendation: {e}")
            return False
