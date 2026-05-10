"""Handle recommendations for new users (cold-start problem)."""

from typing import Dict, Any, List
from utils.logger import logger
from recommendation.tier_mapper import TierMapper
from recommendation.resource_selector import ResourceSelector
from config import MIN_QUIZZES_FOR_PERSONALIZATION


class ColdStartHandler:
    """Handle cold-start recommendations for new users."""

    @staticmethod
    def handle_cold_start(user_id: int) -> Dict[str, Any]:
        """Generate recommendations for new users.
        
        Args:
            user_id: User ID
            
        Returns:
            Dictionary with cold-start recommendations
        """
        try:
            # Default to Tier 3 (Intermediate) for new users
            default_tier = 3
            
            resources = ResourceSelector.select_resources(default_tier, 4)
            
            recommendation = {
                "user_id": user_id,
                "is_cold_start": True,
                "tier": default_tier,
                "resources": resources,
                "message": ColdStartHandler.get_cold_start_message(),
                "next_milestone": MIN_QUIZZES_FOR_PERSONALIZATION,
                "personalization_ready": False,
            }
            
            return recommendation
        except Exception as e:
            logger.error(f"Error handling cold-start: {e}")
            return {}

    @staticmethod
    def get_cold_start_message() -> str:
        """Get cold-start message for user.
        
        Returns:
            Message string
        """
        message = f"""
🌟 Welcome to RecommendIQ!

You're just getting started! We've provided general recommendations to help you begin.

Once you complete {MIN_QUIZZES_FOR_PERSONALIZATION} quizzes, we'll learn your preferences and 
provide personalized recommendations tailored to your learning style!
🚀
        """.strip()
        return message

    @staticmethod
    def should_use_cold_start(quizzes_completed: int) -> bool:
        """Check if cold-start should be used.
        
        Args:
            quizzes_completed: Number of completed quizzes
            
        Returns:
            True if cold-start should be used
        """
        return quizzes_completed < MIN_QUIZZES_FOR_PERSONALIZATION

    @staticmethod
    def get_progress_to_personalization(
        quizzes_completed: int,
    ) -> Dict[str, Any]:
        """Get progress towards personalization.
        
        Args:
            quizzes_completed: Number of completed quizzes
            
        Returns:
            Dictionary with progress info
        """
        remaining = max(0, MIN_QUIZZES_FOR_PERSONALIZATION - quizzes_completed)
        progress_percent = (quizzes_completed / MIN_QUIZZES_FOR_PERSONALIZATION) * 100
        
        return {
            "quizzes_completed": quizzes_completed,
            "quizzes_remaining": remaining,
            "progress_percent": round(progress_percent, 1),
            "personalization_ready": remaining == 0,
            "message": f"🎆 {quizzes_completed}/{MIN_QUIZZES_FOR_PERSONALIZATION} quizzes completed!",
        }

    @staticmethod
    def get_initial_resources() -> List[Dict[str, Any]]:
        """Get initial resources for cold-start users.
        
        Returns:
            List of beginner-friendly resources
        """
        return ResourceSelector.select_resources(tier=3, count=5)
