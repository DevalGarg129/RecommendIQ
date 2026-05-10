"""Train XGBoost model for grade prediction."""

import numpy as np
from typing import Tuple, List
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBClassifier
from utils.logger import logger
from ml.preprocessing import DataPreprocessor
from ml.model_loader import ModelLoader
from config import ML_CONFIG


class ModelTrainer:
    """Train XGBoost model for grade prediction."""

    def __init__(self):
        """Initialize trainer with configuration."""
        self.preprocessor = DataPreprocessor()
        self.label_encoder = LabelEncoder()
        self.model = None

    def train(
        self,
        X: np.ndarray,
        y: np.ndarray,
        test_size: float = 0.2,
        random_state: int = 42,
    ) -> bool:
        """Train XGBoost model.
        
        Args:
            X: Feature matrix
            y: Target labels (grade: A, B, C, D, E)
            test_size: Test set size
            random_state: Random seed
            
        Returns:
            True if successful
        """
        try:
            logger.info("Starting model training...")
            
            # Encode target labels
            y_encoded = self.label_encoder.fit_transform(y)
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y_encoded, test_size=test_size, random_state=random_state
            )
            
            # Preprocess features
            X_train_scaled = self.preprocessor.fit_transform(X_train)
            X_test_scaled = self.preprocessor.transform(X_test)
            
            # Create and train model
            self.model = XGBClassifier(
                max_depth=ML_CONFIG["max_depth"],
                learning_rate=ML_CONFIG["learning_rate"],
                n_estimators=ML_CONFIG["n_estimators"],
                random_state=random_state,
                eval_metric="mlogloss",
            )
            
            self.model.fit(
                X_train_scaled,
                y_train,
                eval_set=[(X_test_scaled, y_test)],
                verbose=False,
            )
            
            logger.info("Model training completed successfully")
            return True
        except Exception as e:
            logger.error(f"Error training model: {e}")
            return False

    def save_artifacts(self) -> bool:
        """Save trained model and preprocessing artifacts.
        
        Returns:
            True if successful
        """
        try:
            success = True
            success &= ModelLoader.save_model(self.model)
            success &= self.preprocessor.save()
            success &= ModelLoader.save_label_encoder(self.label_encoder)
            
            if success:
                logger.info("All artifacts saved successfully")
            return success
        except Exception as e:
            logger.error(f"Error saving artifacts: {e}")
            return False

    def get_feature_importance(self) -> dict:
        """Get feature importance scores.
        
        Returns:
            Dictionary of feature importance scores
        """
        if self.model is None:
            return {}
        
        try:
            importances = self.model.feature_importances_
            feature_names = [
                "attempts_per_week",
                "retry_rate",
                "active_days",
                "avg_quiz_time",
                "engagement_regularity",
                "score_improvement_slope",
                "performance_trend",
            ]
            
            return {
                name: float(importance)
                for name, importance in zip(feature_names, importances)
            }
        except Exception as e:
            logger.error(f"Error getting feature importance: {e}")
            return {}
