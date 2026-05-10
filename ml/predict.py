"""Generate predictions using trained model."""

import numpy as np
from typing import Tuple, Dict, Any
from utils.logger import logger
from ml.model_loader import ModelLoader
from ml.feature_engineering import FeatureEngineer


class Predictor:
    """Generate predictions using trained XGBoost model."""

    def __init__(self):
        """Initialize predictor with loaded model and artifacts."""
        self.model, self.scaler, self.label_encoder = ModelLoader.load_all()
        self.is_ready = all([self.model, self.scaler, self.label_encoder])

    def predict(
        self, features: np.ndarray
    ) -> Tuple[str, float, Dict[str, float]]:
        """Generate grade prediction.
        
        Args:
            features: Feature vector
            
        Returns:
            Tuple of (predicted_grade, confidence, probabilities)
        """
        try:
            if not self.is_ready:
                logger.error("Model not ready for prediction")
                return "C", 0.0, {}  # Default to middle tier
            
            # Scale features
            features_scaled = self.scaler.transform(features)
            
            # Get predictions
            prediction = self.model.predict(features_scaled)[0]
            probabilities = self.model.predict_proba(features_scaled)[0]
            
            # Decode grade
            predicted_grade = self.label_encoder.inverse_transform([prediction])[0]
            
            # Get confidence (highest probability)
            confidence = float(np.max(probabilities))
            
            # Get probability distribution
            prob_dict = {
                grade: float(prob)
                for grade, prob in zip(self.label_encoder.classes_, probabilities)
            }
            
            return predicted_grade, confidence, prob_dict
        except Exception as e:
            logger.error(f"Error in prediction: {e}")
            return "C", 0.0, {}

    def predict_with_analytics(
        self, analytics_data: Dict[str, Any]
    ) -> Tuple[str, float, Dict[str, float]]:
        """Generate prediction from analytics data.
        
        Args:
            analytics_data: Dictionary with analytics metrics
            
        Returns:
            Tuple of (predicted_grade, confidence, probabilities)
        """
        try:
            # Build features from analytics
            features, _ = FeatureEngineer.build_features(analytics_data)
            
            if features.size == 0:
                logger.warning("Failed to build features")
                return "C", 0.0, {}
            
            # Generate prediction
            return self.predict(features)
        except Exception as e:
            logger.error(f"Error in analytics prediction: {e}")
            return "C", 0.0, {}

    def batch_predict(self, features_list: np.ndarray) -> list:
        """Generate predictions for multiple feature vectors.
        
        Args:
            features_list: Array of feature vectors
            
        Returns:
            List of predictions
        """
        try:
            if not self.is_ready:
                logger.error("Model not ready for prediction")
                return []
            
            # Scale features
            features_scaled = self.scaler.transform(features_list)
            
            # Get predictions
            predictions = self.model.predict(features_scaled)
            
            # Decode grades
            grades = self.label_encoder.inverse_transform(predictions)
            
            return list(grades)
        except Exception as e:
            logger.error(f"Error in batch prediction: {e}")
            return []

    def get_prediction_explanation(self, analytics_data: Dict[str, Any]) -> str:
        """Get explanation for prediction.
        
        Args:
            analytics_data: Dictionary with analytics metrics
            
        Returns:
            Explanation string
        """
        try:
            grade, confidence, probabilities = self.predict_with_analytics(
                analytics_data
            )
            
            explanation = f"""
📊 Performance Prediction: {grade}
Confidence: {confidence * 100:.1f}%

Based on:
- Attempts/week: {analytics_data.get('attempts_per_week', 0)}
- Retry rate: {analytics_data.get('retry_rate', 0):.2f}
- Active days: {analytics_data.get('active_days', 0)}
- Engagement: {analytics_data.get('engagement_regularity', 0):.2f}
- Trend: {analytics_data.get('performance_trend', 'Unknown')}
            """.strip()
            
            return explanation
        except Exception as e:
            logger.error(f"Error generating explanation: {e}")
            return "Unable to generate prediction explanation."
