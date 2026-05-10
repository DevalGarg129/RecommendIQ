"""Handle /profile command."""

from services.user_service import UserService
from quizzes.quiz_manager import QuizManager
from utils.logger import logger


async def handle_profile(update, context):
    """Handle profile command.
    
    Args:
        update: Telegram update
        context: Telegram context
    """
    try:
        user_id = update.effective_user.id
        
        # Get user profile
        user = UserService.get_user(user_id)
        if not user:
            await update.message.reply_text("Please start with /start first.")
            return
        
        # Get quiz statistics
        stats = QuizManager.get_quiz_statistics(user_id)
        
        message = f"""
👤 Your Profile

Name: {user.get('name', 'Unknown')}
Joined: {user.get('created_at', 'Unknown').split('T')[0]}

📊 Statistics:
- Quizzes Completed: {stats.get('total_quizzes', 0)}
- Average Score: {stats.get('average_score', 0):.1f}%
- Highest Score: {stats.get('highest_score', 0)}%
- Lowest Score: {stats.get('lowest_score', 0)}%
- Current Tier: {user.get('current_tier', 3)}
        """.strip()
        
        await update.message.reply_text(message)
        logger.info(f"Profile command from user {user_id}")
    except Exception as e:
        logger.error(f"Error in profile handler: {e}")
        await update.message.reply_text("Error loading profile. Please try again.")
