"""Quiz button definitions."""

from telegram import InlineKeyboardMarkup, InlineKeyboardButton
from typing import List


def get_quiz_buttons() -> InlineKeyboardMarkup:
    """Get quiz action buttons.
    
    Returns:
        InlineKeyboardMarkup with quiz buttons
    """
    keyboard = [
        [InlineKeyboardButton("🚀 Begin", callback_data="quiz_begin")],
        [InlineKeyboardButton("➡️ Next", callback_data="quiz_next")],
        [InlineKeyboardButton("✍️ Submit", callback_data="quiz_submit")],
        [InlineKeyboardButton("🛹 Finish", callback_data="quiz_finish")],
    ]
    
    return InlineKeyboardMarkup(keyboard)


def get_answer_buttons(options: List[str]) -> InlineKeyboardMarkup:
    """Get answer option buttons.
    
    Args:
        options: List of answer options
        
    Returns:
        InlineKeyboardMarkup with answer buttons
    """
    keyboard = []
    for i, option in enumerate(options, 1):
        keyboard.append(
            [InlineKeyboardButton(option, callback_data=f"answer_{i}")]
        )
    
    return InlineKeyboardMarkup(keyboard)


def get_quiz_navigation_buttons() -> InlineKeyboardMarkup:
    """Get quiz navigation buttons.
    
    Returns:
        InlineKeyboardMarkup with navigation buttons
    """
    keyboard = [
        [InlineKeyboardButton("⬅️ Previous", callback_data="prev"), 
         InlineKeyboardButton("Next ➡️", callback_data="next")],
        [InlineKeyboardButton("🎆 Finish Quiz", callback_data="finish")],
    ]
    
    return InlineKeyboardMarkup(keyboard)
