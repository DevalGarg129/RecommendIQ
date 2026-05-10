"""Detect and classify user learning styles."""

from typing import Dict, List, Any
from utils.logger import logger


class LearningStyleDetector:
    """Classify user learning styles based on behavior."""

    @staticmethod
    def detect_learning_style(user_id: int, activity_data: Dict[str, Any]) -> Dict[str, Any]:
        """Classify user learning style.
        
        Args:
            user_id: User ID
            activity_data: Dictionary with engagement metrics
            
        Returns:
            Dictionary with learning style classification
        """
        classification = {
            "user_id": user_id,
            "primary_style": "unknown",
            "characteristics": [],
            "recommended_approach": [],
        }
        
        try:
            consistency = activity_data.get("consistency_score", 0)
            learning_freq = activity_data.get("learning_frequency", "low")
            engagement_reg = activity_data.get("engagement_regularity", 0)
            
            # Classify based on metrics
            if consistency > 70 and engagement_reg >= 2.0:
                classification["primary_style"] = "consistent"
                classification["characteristics"] = [
                    "Regular learner",
                    "Steady progress",
                    "Reliable engagement",
                ]
                classification["recommended_approach"] = [
                    "Maintain your daily routine",
                    "Gradually increase difficulty",
                ]
            elif learning_freq == "high" and engagement_reg > 2.5:
                classification["primary_style"] = "fast"
                classification["characteristics"] = [
                    "Quick learner",
                    "High engagement",
                    "Rapid progress",
                ]
                classification["recommended_approach"] = [
                    "Challenge yourself with advanced topics",
                    "Take assessments frequently",
                ]
            elif engagement_reg < 1.0 or learning_freq == "low":
                classification["primary_style"] = "struggling"
                classification["characteristics"] = [
                    "Inconsistent engagement",
                    "Needs support",
                    "Variable progress",
                ]
                classification["recommended_approach"] = [
                    "Start with foundational topics",
                    "Use shorter study sessions",
                    "Consider one-on-one guidance",
                ]
            else:
                classification["primary_style"] = "balanced"
                classification["characteristics"] = [
                    "Moderate engagement",
                    "Steady learner",
                    "Flexible approach",
                ]
                classification["recommended_approach"] = [
                    "Maintain current pace",
                    "Explore diverse topics",
                ]
            
            return classification
        except Exception as e:
            logger.error(f"Error detecting learning style: {e}")
            return classification

    @staticmethod
    def get_personalized_tips(learning_style: str) -> List[str]:
        """Get personalized learning tips based on style.
        
        Args:
            learning_style: Learning style classification
            
        Returns:
            List of personalized tips
        """
        tips_map = {
            "consistent": [
                "Keep up your daily learning habit",
                "Consider increasing quiz frequency",
                "Explore related topics for broader knowledge",
            ],
            "fast": [
                "Challenge yourself with expert-level content",
                "Consider mentoring others",
                "Take comprehensive assessments",
            ],
            "struggling": [
                "Review foundational concepts",
                "Take more time per topic",
                "Break topics into smaller chunks",
                "Seek additional resources",
            ],
            "balanced": [
                "You're on a great track",
                "Try mixing different types of resources",
                "Gradually challenge yourself more",
            ],
            "inactive": [
                "Get started with beginner topics",
                "Set a daily learning goal",
                "Join a study community for motivation",
            ],
        }
        
        return tips_map.get(learning_style, ["Keep learning!"])
