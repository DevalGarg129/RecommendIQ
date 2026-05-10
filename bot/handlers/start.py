"""Handle /start command."""

from services.user_service import UserService
from utils.logger import logger
from utils.constants import WELCOME_MESSAGE


async def handle_start(update, context):
    """Handle bot start command.
    
    Args:
        update: Telegram update
        context: Telegram context
    """
    try:
        user_id = update.effective_user.id
        user_name = update.effective_user.first_name or "there"
        user_name = (
            user_name.encode("utf-8", "replace")
            .decode("utf-8", "replace")
        )
        
        # Check if user exists
        user = UserService.get_user(user_id)
        
        if not user:
            # Create new user
            UserService.create_user(user_id, user_name)
            message = f"{WELCOME_MESSAGE}\n\nLet's start with /help to see all commands!"
        else:
            message = f"Welcome back, {user_name}! 👋"
        
        message_target = update.message or getattr(update, "effective_message", None)
        if message_target:
            await message_target.reply_text(message)
        else:
            logger.error("Start handler has no message target to reply to")

        logger.info(f"Start command from user {user_id}")
    except Exception as e:
        logger.error(f"Error in start handler: {e}")
        await update.message.reply_text("An error occurred. Please try again.")
