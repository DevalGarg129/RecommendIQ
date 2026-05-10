"""Motivational messages for learners."""

import random

MESS AGES = [
    "🌟 Keep going, you're doing great!",
    "🚀 Small steps every day lead to big progress.",
    "💪 You're getting stronger every quiz!",
    "🎉 Great performance! You're crushing it!",
    "😀 Celebrate every step forward!",
    "🔗 Consistency is key - keep the streak going!",
    "🌈 Your effort is paying off!",
    "🙋‍♂️ Learning is a journey, enjoy it!",
    "🌟 You're on track for amazing growth!",
    "👏 Your dedication is inspiring!",
]


def get_motivational_message() -> str:
    """Get random motivational message.
    
    Returns:
        Random motivational message
    """
    return random.choice(MESSAGES)


def get_streak_message(streak_days: int) -> str:
    """Get streak-based motivational message.
    
    Args:
        streak_days: Number of consecutive days
        
    Returns:
        Motivational message for streak
    """
    if streak_days < 3:
        return "🌤️ Getting started! Keep going!"
    elif streak_days < 7:
        return "🔥 You're on fire! Keep the momentum!"
    elif streak_days < 14:
        return "🎆 Incredible streak! You're unstoppable!"
    elif streak_days < 30:
        return "💪 Amazing dedication! You're a learning machine!"
    else:
        return "🤟 Legend status! You're setting an example!"


def get_performance_message(score: float, previous_score: float = 0) -> str:
    """Get performance-based message.
    
    Args:
        score: Current score
        previous_score: Previous score for comparison
        
    Returns:
        Performance message
    """
    if score >= 90:
        return "🌟 Outstanding! Perfect or near-perfect score!"
    elif score >= 80:
        return "👍 Excellent work! You really know your stuff!"
    elif score >= 70:
        return "👼 Good job! Keep practicing to improve!"
    elif score >= 60:
        return "📋 Not bad! Review the weak areas."
    else:
        return "🔍 Let's review the fundamentals and try again!"
