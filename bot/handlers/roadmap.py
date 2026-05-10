"""Handle /roadmap command."""

from services.user_service import UserService
from services.recommendation_service import RecommendationService
from analytics.engagement_tracker import EngagementTracker
from quizzes.quiz_manager import QuizManager
from utils.logger import logger


async def handle_roadmap(update, context):
    """Handle roadmap command.
    
    Args:
        update: Telegram update
        context: Telegram context
    """
    try:
        user_id = update.effective_user.id
        
        # Get user
        user = UserService.get_user(user_id)
        if not user:
            await update.message.reply_text("Please start with /start first.")
            return
        
        # Get analytics data
        activity_logs = EngagementTracker.get_user_activity_logs(user_id)
        quiz_history = QuizManager.get_user_quizzes(user_id)
        
        analytics_data = {
            "average_score": sum([q.get('score', 0) for q in quiz_history]) / len(quiz_history) if quiz_history else 50,
            "weak_topics": [],
        }
        
        # Generate roadmap
        rec_service = RecommendationService()
        roadmap = rec_service.get_roadmap(user_id, analytics_data)
        
        if roadmap:
            from recommendation.roadmap_generator import RoadmapGenerator
            message = RoadmapGenerator.format_roadmap_for_display(roadmap)
        else:
            message = "Roadmap not available. Complete more quizzes!"
        
        await update.message.reply_text(message)
        logger.info(f"Roadmap command from user {user_id}")
    except Exception as e:
        logger.error(f"Error in roadmap handler: {e}")
        await update.message.reply_text("Error generating roadmap. Please try again.")
