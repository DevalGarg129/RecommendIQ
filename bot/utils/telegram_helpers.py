"""Telegram helper functions."""

from typing import Callable, Any
from utils.logger import logger


async def send_message(bot, chat_id: int, text: str, **kwargs) -> bool:
    """Send message to user.
    
    Args:
        bot: Telegram bot instance
        chat_id: Chat ID
        text: Message text
        **kwargs: Additional arguments (reply_markup, parse_mode, etc.)
        
    Returns:
        True if successful
    """
    try:
        await bot.send_message(chat_id=chat_id, text=text, **kwargs)
        return True
    except Exception as e:
        logger.error(f"Error sending message: {e}")
        return False


async def send_typing_indicator(bot, chat_id: int) -> bool:
    """Send typing indicator.
    
    Args:
        bot: Telegram bot instance
        chat_id: Chat ID
        
    Returns:
        True if successful
    """
    try:
        await bot.send_chat_action(chat_id, "typing")
        return True
    except Exception as e:
        logger.error(f"Error sending typing indicator: {e}")
        return False


async def edit_message(bot, chat_id: int, message_id: int, text: str, **kwargs) -> bool:
    """Edit existing message.
    
    Args:
        bot: Telegram bot instance
        chat_id: Chat ID
        message_id: Message ID to edit
        text: New message text
        **kwargs: Additional arguments
        
    Returns:
        True if successful
    """
    try:
        await bot.edit_message_text(chat_id=chat_id, message_id=message_id, text=text, **kwargs)
        return True
    except Exception as e:
        logger.error(f"Error editing message: {e}")
        return False


async def delete_message(bot, chat_id: int, message_id: int) -> bool:
    """Delete message.
    
    Args:
        bot: Telegram bot instance
        chat_id: Chat ID
        message_id: Message ID
        
    Returns:
        True if successful
    """
    try:
        await bot.delete_message(chat_id=chat_id, message_id=message_id)
        return True
    except Exception as e:
        logger.error(f"Error deleting message: {e}")
        return False


def error_handler(func: Callable) -> Callable:
    """Decorator for error handling.
    
    Args:
        func: Function to wrap
        
    Returns:
        Wrapped function
    """
    async def wrapper(*args, **kwargs):
        try:
            return await func(*args, **kwargs)
        except Exception as e:
            logger.error(f"Error in {func.__name__}: {e}")
            # Try to send error message to user
            if len(args) > 0 and hasattr(args[0], 'message'):
                try:
                    await args[0].message.reply_text(
                        "😬 An error occurred. Please try again later."
                    )
                except:
                    pass
    
    return wrapper
