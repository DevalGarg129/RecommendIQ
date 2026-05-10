"""Generate personalized learning roadmaps."""

from typing import Dict, List, Any
from utils.logger import logger
from recommendation.tier_mapper import TierMapper
from analytics.weak_topic_detector import WeakTopicDetector


class RoadmapGenerator:
    """Generate personalized learning roadmaps."""

    @staticmethod
    def generate_roadmap(user_id: int, analytics_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate learning roadmap for user.
        
        Args:
            user_id: User ID
            analytics_data: Dictionary with analytics metrics
            
        Returns:
            Dictionary with learning roadmap
        """
        try:
            current_tier = TierMapper.score_to_tier(
                analytics_data.get("average_score", 50)
            )
            
            roadmap = {
                "user_id": user_id,
                "current_tier": current_tier,
                "current_tier_description": TierMapper.get_tier_description(current_tier),
                "milestones": RoadmapGenerator._generate_milestones(current_tier),
                "next_steps": RoadmapGenerator._get_next_steps(current_tier),
                "estimated_duration_weeks": RoadmapGenerator._estimate_duration(current_tier),
                "weak_topics": analytics_data.get("weak_topics", []),
            }
            
            return roadmap
        except Exception as e:
            logger.error(f"Error generating roadmap: {e}")
            return {}

    @staticmethod
    def _generate_milestones(current_tier: int) -> List[Dict[str, Any]]:
        """Generate learning milestones.
        
        Args:
            current_tier: Current tier number
            
        Returns:
            List of milestone dictionaries
        """
        milestones = []
        
        milestone_templates = [
            {
                "title": "Solidify Fundamentals",
                "description": "Master the core concepts and basic principles",
                "duration_days": 7,
            },
            {
                "title": "Build Practical Skills",
                "description": "Apply knowledge to real-world problems",
                "duration_days": 14,
            },
            {
                "title": "Deepen Understanding",
                "description": "Explore advanced concepts and edge cases",
                "duration_days": 14,
            },
            {
                "title": "Expert Mastery",
                "description": "Achieve expert-level proficiency",
                "duration_days": 21,
            },
        ]
        
        # Generate milestones based on current tier
        for i in range(current_tier, 5):
            milestone = milestone_templates[i - 1].copy() if i - 1 < len(
                milestone_templates
            ) else {}
            milestone["tier"] = i
            milestone["status"] = "completed" if i < current_tier else "in_progress" if i == current_tier else "upcoming"
            milestones.append(milestone)
        
        return milestones

    @staticmethod
    def _get_next_steps(current_tier: int) -> List[str]:
        """Get recommended next steps.
        
        Args:
            current_tier: Current tier number
            
        Returns:
            List of next step recommendations
        """
        next_steps_map = {
            1: [
                "Review basic concepts daily",
                "Solve simple practice problems",
                "Take 5-10 minute quizzes",
                "Progress to Tier 2 when comfortable",
            ],
            2: [
                "Solve intermediate problems",
                "Practice for 20-30 minutes",
                "Understand real-world applications",
                "Prepare for Tier 3 challenges",
            ],
            3: [
                "Work on complex problems",
                "Study for 30-45 minutes daily",
                "Explore advanced topics",
                "Consider mentoring others",
            ],
            4: [
                "Tackle challenging problems",
                "Study for 45-60 minutes daily",
                "Explore expert-level topics",
                "Contribute to discussions",
            ],
            5: [
                "Master cutting-edge topics",
                "Create advanced projects",
                "Mentor and teach others",
                "Stay updated with latest developments",
            ],
        }
        
        return next_steps_map.get(current_tier, [])

    @staticmethod
    def _estimate_duration(current_tier: int) -> int:
        """Estimate duration to reach expert level.
        
        Args:
            current_tier: Current tier number
            
        Returns:
            Estimated weeks to reach Tier 5
        """
        durations = {1: 12, 2: 10, 3: 8, 4: 5, 5: 0}
        return durations.get(current_tier, 12)

    @staticmethod
    def format_roadmap_for_display(roadmap: Dict[str, Any]) -> str:
        """Format roadmap for Telegram display.
        
        Args:
            roadmap: Roadmap dictionary
            
        Returns:
            Formatted string
        """
        text = f"""
🗣️ Your Learning Roadmap

Current Level: {roadmap.get('current_tier_description', 'Unknown')}

Milestones:
        """.strip()
        
        for milestone in roadmap.get("milestones", []):
            status_emoji = {"completed": "✅", "in_progress": "💯", "upcoming": "⬜"}.get(
                milestone.get("status"), "❓"
            )
            text += f"\n{status_emoji} {milestone.get('title', 'Unknown')}"
        
        text += f"\n\nEstimated time to expert level: {roadmap.get('estimated_duration_weeks', 'N/A')} weeks"
        
        return text
