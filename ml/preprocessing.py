"""Data preprocessing for ML pipeline."""

import numpy as np
from typing import List, Tuple
from sklearn.preprocessing import StandardScaler
import joblib
from utils.logger import logger
from config import SCALER_PATH


class DataPreprocessor:
    """Preprocess features for ML model."""

    def __init__(self):
        """Initialize preprocessor with scaler."""
        self.scaler = StandardScaler()
        self.is_fitted = False

    def fit(self, features: np.ndarray) -> bool:
        """Fit scaler on training data.
        
        Args:
            features: Training feature matrix
            
        Returns:
            True if successful
        """
        try:
            self.scaler.fit(features)
            self.is_fitted = True
            return True
        except Exception as e:
            logger.error(f"Error fitting scaler: {e}")
            return False

    def transform(self, features: np.ndarray) -> np.ndarray:
        """Transform features using fitted scaler.
        
        Args:
            features: Feature matrix to transform
            
        Returns:
            Transformed features
        """
        try:
            if not self.is_fitted:
                logger.warning("Scaler not fitted yet. Fitting on current data.")
                self.fit(features)
            
            return self.scaler.transform(features)
        except Exception as e:
            logger.error(f"Error transforming features: {e}")
            return features

    def fit_transform(self, features: np.ndarray) -> np.ndarray:
        """Fit scaler and transform features.
        
        Args:
            features: Feature matrix
            
        Returns:
            Transformed features
        """
        try:
            return self.scaler.fit_transform(features)
        except Exception as e:
            logger.error(f"Error in fit_transform: {e}")
            return features

    def save(self) -> bool:
        """Save fitted scaler to disk.
        
        Returns:
            True if successful
        """
        try:
            joblib.dump(self.scaler, SCALER_PATH)
            logger.info(f"Scaler saved to {SCALER_PATH}")
            return True
        except Exception as e:
            logger.error(f"Error saving scaler: {e}")
            return False

    def load(self) -> bool:
        """Load fitted scaler from disk.
        
        Returns:
            True if successful
        """
        try:
            self.scaler = joblib.load(SCALER_PATH)
            self.is_fitted = True
            logger.info(f"Scaler loaded from {SCALER_PATH}")
            return True
        except Exception as e:
            logger.error(f"Error loading scaler: {e}")
            return False

    def handle_missing_values(self, features: np.ndarray) -> np.ndarray:
        """Handle missing values in features.
        
        Args:
            features: Feature matrix
            
        Returns:
            Features with missing values handled
        """
        # Replace NaN with column mean
        col_means = np.nanmean(features, axis=0)
        indices = np.where(np.isnan(features))
        features[indices] = np.take(col_means, indices[1])
        return features

    def clip_outliers(self, features: np.ndarray, std_dev: float = 3.0) -> np.ndarray:
        """Clip outliers using standard deviation.
        
        Args:
            features: Feature matrix
            std_dev: Number of standard deviations for clipping
            
        Returns:
            Features with outliers clipped
        """
        return np.clip(
            features,
            np.mean(features, axis=0) - std_dev * np.std(features, axis=0),
            np.mean(features, axis=0) + std_dev * np.std(features, axis=0),
        )
