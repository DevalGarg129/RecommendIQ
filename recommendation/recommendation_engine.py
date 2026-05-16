"""Main recommendation engine orchestrator."""

from typing import Dict, Any
from datetime import datetime

from utils.json_manager import JSONManager
from utils.logger import logger

from ml.predict import Predictor
from recommendation.tier_mapper import TierMapper
from recommendation.resource_selector import ResourceSelector
from recommendation.cold_start_handler import ColdStartHandler

from config import (
    RECOMMENDATIONS_DB,
    MIN_QUIZZES_FOR_PERSONALIZATION,
)


class RecommendationEngine:
    """Main recommendation engine."""

    def __init__(self):
        """Initialize engine with components."""

        self.predictor = Predictor()
        self.tier_mapper = TierMapper()
        self.resource_selector = ResourceSelector()
        self.cold_start_handler = ColdStartHandler()

        logger.info("RecommendationEngine initialized")

    def recommend(
        self,
        user_id: int,
        analytics_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate recommendations for user."""

        try:
            logger.info(
                f"Starting recommendation for user {user_id}"
            )

            logger.info(
                f"Analytics received: {analytics_data}"
            )

            quizzes_completed = analytics_data.get(
                "quizzes_completed",
                0
            )

            logger.info(
                f"Quizzes completed: {quizzes_completed}"
            )

            # TEMPORARILY DISABLED
            # Cold-start handling bypassed for debugging

            # if quizzes_completed < MIN_QUIZZES_FOR_PERSONALIZATION:
            #     return self.cold_start_handler.handle_cold_start(
            #         user_id
            #     )

            # ----------------------------------------
            # Generate prediction
            # ----------------------------------------

            grade, confidence, probabilities = (
                self.predictor.predict_with_analytics(
                    analytics_data
                )
            )

            logger.info(
                f"Prediction successful: "
                f"grade={grade}, "
                f"confidence={confidence}"
            )

            # ----------------------------------------
            # Map grade to tier
            # ----------------------------------------

            tier = self.tier_mapper.grade_to_tier(
                grade
            )

            logger.info(
                f"Mapped tier: {tier}"
            )

            # ----------------------------------------
            # TEMPORARY HARDCODED RESOURCES
            # ----------------------------------------

            resources = [
                {
                    "title": "DSA Roadmap"
                },
                {
                    "title": "System Design Basics"
                },
                {
                    "title": "Machine Learning Intro"
                },
            ]

            logger.info(
                f"Resources generated: {resources}"
            )

            # ----------------------------------------
            # Build response
            # ----------------------------------------

            recommendation = {
                "user_id": user_id,
                "predicted_grade": grade,
                "confidence": confidence,
                "tier": tier,
                "resources": resources,
                "generated_at": (
                    datetime.now().isoformat()
                ),
            }

            logger.info(
                f"Final recommendation: "
                f"{recommendation}"
            )

            # ----------------------------------------
            # Save recommendation
            # ----------------------------------------

            self._save_recommendation(
                recommendation
            )

            return recommendation

        except Exception as e:
            logger.error(
                f"Error generating recommendation: {e}"
            )

            return {
                "user_id": user_id,
                "predicted_grade": "Unknown",
                "confidence": 0.0,
                "tier": "Beginner",
                "resources": [
                    {
                        "title":
                        "Unable to generate recommendations"
                    }
                ],
                "generated_at": (
                    datetime.now().isoformat()
                ),
            }

    def recommend_topic_specific(
        self,
        user_id: int,
        topic: str,
        performance: float
    ) -> Dict[str, Any]:
        """Generate topic-specific recommendations."""

        try:
            logger.info(
                f"Generating topic recommendations "
                f"for user {user_id}"
            )

            tier = self.tier_mapper.score_to_tier(
                performance
            )

            logger.info(
                f"Topic tier: {tier}"
            )

            resources = (
                self.resource_selector
                .select_resources_for_topic(
                    topic,
                    tier
                )
            )

            logger.info(
                f"Topic resources: {resources}"
            )

            return {
                "user_id": user_id,
                "topic": topic,
                "tier": tier,
                "performance": performance,
                "resources": resources,
            }

        except Exception as e:
            logger.error(
                f"Error generating "
                f"topic recommendations: {e}"
            )

            return {}

    def _save_recommendation(
        self,
        recommendation: Dict[str, Any]
    ) -> bool:
        """Save recommendation to database."""

        try:
            recommendations = JSONManager.read_json(
                RECOMMENDATIONS_DB
            )

            if not isinstance(
                recommendations,
                list
            ):
                recommendations = []

            recommendations.append(
                recommendation
            )

            success = JSONManager.write_json(
                RECOMMENDATIONS_DB,
                recommendations
            )

            logger.info(
                f"Recommendation saved: {success}"
            )

            return success

        except Exception as e:
            logger.error(
                f"Error saving recommendation: {e}"
            )

            return False