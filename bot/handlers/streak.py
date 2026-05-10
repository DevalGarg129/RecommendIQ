"""Handle /streak command."""

from services.user_service import UserService
from analytics.consistency_tracker import ConsistencyTracker
from analytics.engagement_tracker import EngagementTracker
from utils.logger import logger


async def handle_streak(update, context):
    """Handle streak command.
    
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
        
        # Calculate streak
        streak = ConsistencyTracker.calculate_streak(activity_logs)
        
        message = f"""
🔥 Your Learning Streak

Current Streak: {streak} days

Keep it up! Consistent learning is the key to success. 🚀
        """.strip()
        
        await update.message.reply_text(message)
        logger.info(f"Streak command from user {user_id}")
    except Exception as e:
        logger.error(f"Error in streak handler: {e}")
        await update.message.reply_text("Error calculating streak. Please try again.")
