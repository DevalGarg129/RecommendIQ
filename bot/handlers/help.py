"""Handle /help command."""

from utils.logger import logger


async def handle_help(update, context):
    """Handle help command.
    
    Args:
        update: Telegram update
        context: Telegram context
    """
    try:
        message = """
🎉 RecommendIQ - Your Personal Learning Assistant

📄 Available Commands:

/start - Initialize your account
/quiz - Take a quiz
/recommend - Get personalized recommendations
/profile - View your profile
/report - Get weekly report
/roadmap - View your learning roadmap
/streak - Check your learning streak
/help - Show this message

🚀 Features:
✓ Personalized learning paths
✓ Performance predictions
✓ Weak topic detection
✓ Progress tracking
✓ Streak management
📈 Weekly reports
💭 Motivation messages

👉 Get started with /quiz!
        """.strip()
        
        await update.message.reply_text(message)
        logger.info(f"Help command from user {update.effective_user.id}")
    except Exception as e:
        logger.error(f"Error in help handler: {e}")
        await update.message.reply_text("Error loading help. Please try again.")
