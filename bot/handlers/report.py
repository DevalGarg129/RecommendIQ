"""Handle /report command."""

from services.user_service import UserService
from services.report_service import ReportService
from analytics.engagement_tracker import EngagementTracker
from quizzes.quiz_manager import QuizManager
from utils.logger import logger


async def handle_report(update, context):
    """Handle report command.
    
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
        
        # Get activity logs
        activity_logs = EngagementTracker.get_user_activity_logs(user_id)
        quiz_history = QuizManager.get_user_quizzes(user_id)
        
        # Prepare analytics data for report
        analytics_data = {
            "quizzes_completed": len(quiz_history),
            "average_score": sum([q.get('score', 0) for q in quiz_history]) / len(quiz_history) if quiz_history else 0,
            "streak_days": len(set(log.get('timestamp', '').split('T')[0] for log in activity_logs)),
            "weak_topics": [],
        }
        
        # Generate report
        report = ReportService.generate_weekly_report(user_id, analytics_data)
        
        message = report.get('summary', 'Report not available')
        
        await update.message.reply_text(message)
        logger.info(f"Report command from user {user_id}")
    except Exception as e:
        logger.error(f"Error in report handler: {e}")
        await update.message.reply_text("Error generating report. Please try again.")
