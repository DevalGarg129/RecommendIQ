"""Inline keyboard buttons."""

from telegram import InlineKeyboardMarkup, InlineKeyboardButton


def get_inline_buttons() -> InlineKeyboardMarkup:
    """Get generic inline buttons.
    
    Returns:
        InlineKeyboardMarkup with inline buttons
    """
    keyboard = [
        [InlineKeyboardButton("✅ Yes", callback_data="yes"), 
         InlineKeyboardButton("❌ No", callback_data="no")],
    ]
    
    return InlineKeyboardMarkup(keyboard)


def get_confirmation_buttons() -> InlineKeyboardMarkup:
    """Get confirmation buttons.
    
    Returns:
        InlineKeyboardMarkup with confirm/cancel buttons
    """
    keyboard = [
        [InlineKeyboardButton("✅ Confirm", callback_data="confirm"), 
         InlineKeyboardButton("❌ Cancel", callback_data="cancel")],
    ]
    
    return InlineKeyboardMarkup(keyboard)


def get_recommendation_buttons() -> InlineKeyboardMarkup:
    """Get recommendation action buttons.
    
    Returns:
        InlineKeyboardMarkup with recommendation buttons
    """
    keyboard = [
        [InlineKeyboardButton("👀 View Details", callback_data="rec_details")],
        [InlineKeyboardButton("📚 Learn More", callback_data="rec_learn")],
        [InlineKeyboardButton("🛑️ Skip", callback_data="rec_skip")],
    ]
    
    return InlineKeyboardMarkup(keyboard)
