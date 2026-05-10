"""Map grades and scores to learning tiers."""

from utils.logger import logger
from config import GRADE_TO_TIER


class TierMapper:
    """Map performance to learning tiers."""

    @staticmethod
    def grade_to_tier(grade: str) -> int:
        """Map letter grade to tier.
        
        Args:
            grade: Letter grade (A-E)
            
        Returns:
            Tier number (1-5)
        """
        return GRADE_TO_TIER.get(grade, 3)  # Default to Tier 3 (Intermediate)

    @staticmethod
    def score_to_grade(score: float) -> str:
        """Convert percentage score to letter grade.
        
        Args:
            score: Percentage score (0-100)
            
        Returns:
            Letter grade (A-E)
        """
        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "E"

    @staticmethod
    def score_to_tier(score: float) -> int:
        """Convert score directly to tier.
        
        Args:
            score: Percentage score (0-100)
            
        Returns:
            Tier number (1-5)
        """
        grade = TierMapper.score_to_grade(score)
        return TierMapper.grade_to_tier(grade)

    @staticmethod
    def get_tier_description(tier: int) -> str:
        """Get description for tier.
        
        Args:
            tier: Tier number (1-5)
            
        Returns:
            Tier description
        """
        descriptions = {
            1: "Tier 1 - Foundational (Basics & Fundamentals)",
            2: "Tier 2 - Beginner (Building Core Knowledge)",
            3: "Tier 3 - Intermediate (Intermediate Concepts)",
            4: "Tier 4 - Advanced (Advanced Topics)",
            5: "Tier 5 - Expert (Expert-Level Mastery)",
        }
        return descriptions.get(tier, "Unknown Tier")

    @staticmethod
    def get_next_tier(current_tier: int) -> int:
        """Get next tier to progress to.
        
        Args:
            current_tier: Current tier number
            
        Returns:
            Next tier number
        """
        return min(current_tier + 1, 5)

    @staticmethod
    def get_previous_tier(current_tier: int) -> int:
        """Get previous tier to review.
        
        Args:
            current_tier: Current tier number
            
        Returns:
            Previous tier number
        """
        return max(current_tier - 1, 1)
