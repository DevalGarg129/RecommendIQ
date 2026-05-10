"""Handle /recommend command."""

from services.user_service import UserService
from services.analytics_service import AnalyticsService
from services.recommendation_service import RecommendationService
from analytics.engagement_tracker import EngagementTracker
from quizzes.quiz_manager import QuizManager
from utils.logger import logger


async def handle_recommend(update, context):
    """Handle recommendation command.
    
    Args:
        update: Telegram update
        context: Telegram context
    """
    try:
        user_id = update.effective_user.id
        
        # Get user data
        user = UserService.get_user(user_id)
        if not user:
            await update.message.reply_text("Please start with /start first.")
            return
        
        # Get activity logs and quiz history
        activity_logs = EngagementTracker.get_user_activity_logs(user_id)
        quiz_history = QuizManager.get_user_quizzes(user_id)
        
        # Get analytics
        analytics_service = AnalyticsService()
        analytics = analytics_service.get_user_analytics(user_id, activity_logs, quiz_history)
        
        # Get recommendations
        rec_service = RecommendationService()
        recommendations = rec_service.get_recommendations(user_id, analytics.get("analytics", {}))
        
        # Format and send response
        if recommendations:
            message = f"""
📌 Your Personalized Recommendations

Tier: {recommendations.get('tier', 'Unknown')}
Grade: {recommendations.get('predicted_grade', 'C')}
Confidence: {recommendations.get('confidence', 0):.1%}

Recommended Resources:
            """.strip()
            
            for i, resource in enumerate(recommendations.get('resources', [])[:3], 1):
                message += f"\n{i}. {resource.get('title', 'Resource')}"
        else:
            message = "Recommendations not available yet. Complete more quizzes!"
        
        await update.message.reply_text(message)
        logger.info(f"Recommendation command from user {user_id}")
    except Exception as e:
        logger.error(f"Error in recommend handler: {e}")
        await update.message.reply_text("Error generating recommendations. Please try again.")
