"""Main menu keyboard layout."""

from telegram import ReplyKeyboardMarkup, KeyboardButton


def get_main_menu() -> ReplyKeyboardMarkup:
    """Get main menu keyboard.
    
    Returns:
        ReplyKeyboardMarkup with main menu buttons
    """
    keyboard = [
        [KeyboardButton("/quiz"), KeyboardButton("/recommend")],
        [KeyboardButton("/profile"), KeyboardButton("/report")],
        [KeyboardButton("/roadmap"), KeyboardButton("/streak")],
        [KeyboardButton("/help")],
    ]
    
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)


def get_quick_actions() -> ReplyKeyboardMarkup:
    """Get quick actions keyboard.
    
    Returns:
        ReplyKeyboardMarkup with quick action buttons
    """
    keyboard = [
        [KeyboardButton("🎆 Start Quiz"), KeyboardButton("📊 Get Recommendations")],
        [KeyboardButton("👤 My Profile"), KeyboardButton("🔥 My Streak")],
    ]
    
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
