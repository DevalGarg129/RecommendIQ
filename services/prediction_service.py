"""Coordinate ML predictions."""

from typing import Dict, Any, Tuple
from ml.predict import Predictor
from ml.feature_engineering import FeatureEngineer
from utils.logger import logger


class PredictionService:
    """Coordinate prediction operations."""

    def __init__(self):
        """Initialize service with predictor."""
        self.predictor = Predictor()
        self.feature_engineer = FeatureEngineer()

    def predict_user_grade(self, analytics_data: Dict[str, Any]) -> Tuple[str, float]:
        """Predict user's grade.
        
        Args:
            analytics_data: Analytics metrics
            
        Returns:
            Tuple of (grade, confidence)
        """
        try:
            grade, confidence, _ = self.predictor.predict_with_analytics(analytics_data)
            return grade, confidence
        except Exception as e:
            logger.error(f"Error predicting grade: {e}")
            return "C", 0.0

    def get_prediction_explanation(self, analytics_data: Dict[str, Any]) -> str:
        """Get explanation for prediction.
        
        Args:
            analytics_data: Analytics metrics
            
        Returns:
            Explanation string
        """
        try:
            return self.predictor.get_prediction_explanation(analytics_data)
        except Exception as e:
            logger.error(f"Error getting explanation: {e}")
            return "Unable to generate prediction."
