"""Application-wide constants."""

APP_TITLE = "RecommendIQ"
APP_VERSION = "1.0.0"

# Grade boundaries (example: 90-100 = A, 80-89 = B, etc.)
GRADE_BOUNDARIES = {
    "A": (90, 100),
    "B": (80, 89),
    "C": (70, 79),
    "D": (60, 69),
    "E": (0, 59),
}

# Message templates
WELCOME_MESSAGE = "Welcome to RecommendIQ! Let's begin your personalized learning journey."
QUIZ_START_MESSAGE = "Starting quiz... You have {} minutes to complete it."
QUIZ_COMPLETE_MESSAGE = "Quiz completed! Your score: {}%"
RECOMMENDATION_MESSAGE = "Based on your performance, here are personalized resources for you:"
REPORT_MESSAGE = "Here's your weekly learning progress report."
ROADMAP_MESSAGE = "Your personalized learning roadmap:"
STREAK_MESSAGE = "Great streak! You've been active for {} days."
BURNOUT_WARNING = "We noticed a drop in your activity. Remember to take regular breaks!"

# Tier information
TIER_DETAILS = {
    1: {
        "name": "Tier 1 - Foundational",
        "description": "Basic concepts and fundamentals",
        "difficulty": "Beginner",
    },
    2: {
        "name": "Tier 2 - Beginner",
        "description": "Building core knowledge",
        "difficulty": "Beginner",
    },
    3: {
        "name": "Tier 3 - Intermediate",
        "description": "Intermediate concepts",
        "difficulty": "Intermediate",
    },
    4: {
        "name": "Tier 4 - Advanced",
        "description": "Advanced topics",
        "difficulty": "Advanced",
    },
    5: {
        "name": "Tier 5 - Expert",
        "description": "Expert-level mastery",
        "difficulty": "Expert",
    },
}

# Error messages
ERROR_INVALID_USER = "Invalid user ID provided."
ERROR_QUIZ_NOT_FOUND = "Quiz not found."
ERROR_DATABASE_ERROR = "Database error occurred. Please try again."
ERROR_PREDICTION_FAILED = "Prediction generation failed."

# Success messages
SUCCESS_REGISTRATION = "Registration successful!"
SUCCESS_QUIZ_SAVED = "Quiz results saved successfully."
SUCCESS_RECOMMENDATION_GENERATED = "Recommendations generated successfully."

# Days of week
DAYS_OF_WEEK = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

# Report frequency
REPORT_FREQUENCY_WEEKLY = "weekly"
REPORT_FREQUENCY_MONTHLY = "monthly"

# Learning pace types
LEARNING_PACE_SLOW = "slow"
LEARNING_PACE_MODERATE = "moderate"
LEARNING_PACE_FAST = "fast"
