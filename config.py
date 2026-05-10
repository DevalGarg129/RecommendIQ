"""Application configuration and constants."""

import os
from pathlib import Path
from dataclasses import dataclass

# Project root
BASE_DIR = Path(__file__).resolve().parent

# Database paths
DATABASE_DIR = BASE_DIR / "database"
USERS_DB = DATABASE_DIR / "users.json"
QUIZZES_DB = DATABASE_DIR / "quizzes.json"
QUIZ_HISTORY_DB = DATABASE_DIR / "quiz_history.json"
ACTIVITY_LOGS_DB = DATABASE_DIR / "activity_logs.json"
RECOMMENDATIONS_DB = DATABASE_DIR / "recommendations.json"
WEAK_TOPICS_DB = DATABASE_DIR / "weak_topics.json"
STREAKS_DB = DATABASE_DIR / "streaks.json"
REPORTS_DB = DATABASE_DIR / "reports.json"

# Model paths
MODELS_DIR = BASE_DIR / "models"
XGBOOST_MODEL_PATH = MODELS_DIR / "xgboost_model.pkl"
SCALER_PATH = MODELS_DIR / "scaler.pkl"
LABEL_ENCODER_PATH = MODELS_DIR / "label_encoder.pkl"

# Resources paths
RESOURCES_DIR = BASE_DIR / "resources"
TIER1_RESOURCES = RESOURCES_DIR / "tier1_foundational.json"
TIER2_RESOURCES = RESOURCES_DIR / "tier2_beginner.json"
TIER3_RESOURCES = RESOURCES_DIR / "tier3_intermediate.json"
TIER4_RESOURCES = RESOURCES_DIR / "tier4_advanced.json"
TIER5_RESOURCES = RESOURCES_DIR / "tier5_expert.json"

# ML Hyperparameters
ML_CONFIG = {
    "max_depth": 6,
    "learning_rate": 0.1,
    "n_estimators": 100,
    "random_state": 42,
}

# Recommendation thresholds
MIN_QUIZZES_FOR_PERSONALIZATION = 10
MAX_RECOMMENDATIONS = 5
MIN_RECOMMENDATIONS = 3

# Grade to Tier mapping
GRADE_TO_TIER = {
    "A": 5,
    "B": 4,
    "C": 3,
    "D": 2,
    "E": 1,
}

# Tier descriptions
TIER_DESCRIPTIONS = {
    1: "Tier 1 - Foundational",
    2: "Tier 2 - Beginner",
    3: "Tier 3 - Intermediate",
    4: "Tier 4 - Advanced",
    5: "Tier 5 - Expert",
}

# Quiz settings
QUIZ_TIMEOUT_SECONDS = 300  # 5 minutes per quiz
MIN_QUIZ_COMPLETION_TIME = 30  # seconds
MAX_QUIZ_COMPLETION_TIME = 600  # 10 minutes

# Analytics thresholds
BURNOUT_ENGAGEMENT_THRESHOLD = 2  # attempts per week
STREAK_INACTIVITY_DAYS = 3

# Feature names for ML model
FEATURE_NAMES = [
    "attempts_per_week",
    "retry_rate",
    "active_days",
    "avg_quiz_time",
    "engagement_regularity",
    "score_improvement_slope",
    "performance_trend",
]

# Performance trends
TREND_IMPROVING = "improving"
TREND_DECREASING = "decreasing"
TREND_PLATEAU = "plateau"

# Learning styles
LEARNING_STYLE_CONSISTENT = "consistent"
LEARNING_STYLE_FAST = "fast"
LEARNING_STYLE_STRUGGLING = "struggling"
LEARNING_STYLE_INACTIVE = "inactive"


@dataclass
class Settings:
    """Application settings."""

    app_name: str = "RecommendIQ"
    version: str = "1.0.0"
    debug: bool = os.getenv("DEBUG", "True").lower() == "true"
    bot_token: str = os.getenv("BOT_TOKEN", "")
    environment: str = os.getenv("ENVIRONMENT", "development")


settings = Settings()
