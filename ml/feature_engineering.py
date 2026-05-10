"""Feature engineering for ML model."""

import numpy as np
from typing import Dict, List, Tuple
from utils.logger import logger
from config import FEATURE_NAMES


class FeatureEngineer:
    """Engineer features from raw analytics data."""

    @staticmethod
    def build_features(analytics_data: Dict) -> Tuple[np.ndarray, List[str]]:
        """Build feature vector from analytics data.
        
        Args:
            analytics_data: Dictionary with analytics metrics
            
        Returns:
            Tuple of (feature_array, feature_names)
        """
        try:
            features = []
            
            # Feature 1: Attempts per week
            features.append(float(analytics_data.get("attempts_per_week", 0)))
            
            # Feature 2: Retry rate
            features.append(float(analytics_data.get("retry_rate", 0)))
            
            # Feature 3: Active days
            features.append(float(analytics_data.get("active_days", 0)))
            
            # Feature 4: Average quiz time
            features.append(float(analytics_data.get("avg_quiz_time", 0)))
            
            # Feature 5: Engagement regularity
            features.append(float(analytics_data.get("engagement_regularity", 0)))
            
            # Feature 6: Score improvement slope
            features.append(float(analytics_data.get("score_improvement_slope", 0)))
            
            # Feature 7: Performance trend (encoded)
            trend = analytics_data.get("performance_trend", "plateau")
            trend_encoded = {"improving": 1.0, "plateau": 0.0, "decreasing": -1.0}.get(
                trend, 0.0
            )
            features.append(trend_encoded)
            
            feature_array = np.array([features])
            return feature_array, FEATURE_NAMES
        except Exception as e:
            logger.error(f"Error building features: {e}")
            return np.array([]), FEATURE_NAMES

    @staticmethod
    def extract_engagement_features(activity_logs: List[Dict]) -> Dict:
        """Extract engagement-based features.
        
        Args:
            activity_logs: List of activity records
            
        Returns:
            Dictionary of engagement features
        """
        features = {
            "total_activities": len(activity_logs),
            "quiz_attempts": 0,
            "retry_count": 0,
            "unique_dates": 0,
        }
        
        try:
            unique_dates = set()
            
            for log in activity_logs:
                if log.get("activity_type") == "quiz_attempt":
                    features["quiz_attempts"] += 1
                if log.get("activity_type") == "quiz_retry":
                    features["retry_count"] += 1
                
                date = log.get("timestamp", "").split("T")[0]
                if date:
                    unique_dates.add(date)
            
            features["unique_dates"] = len(unique_dates)
            return features
        except Exception as e:
            logger.error(f"Error extracting engagement features: {e}")
            return features

    @staticmethod
    def extract_performance_features(quiz_history: List[Dict]) -> Dict:
        """Extract performance-based features.
        
        Args:
            quiz_history: List of quiz attempt records
            
        Returns:
            Dictionary of performance features
        """
        features = {
            "avg_score": 0.0,
            "max_score": 0.0,
            "min_score": 0.0,
            "score_variance": 0.0,
        }
        
        try:
            scores = [q.get("score", 0) for q in quiz_history if "score" in q]
            
            if scores:
                features["avg_score"] = round(np.mean(scores), 2)
                features["max_score"] = float(np.max(scores))
                features["min_score"] = float(np.min(scores))
                features["score_variance"] = round(float(np.var(scores)), 2)
            
            return features
        except Exception as e:
            logger.error(f"Error extracting performance features: {e}")
            return features

    @staticmethod
    def normalize_features(features: Dict) -> Dict:
        """Normalize feature values to 0-1 range.
        
        Args:
            features: Dictionary of features
            
        Returns:
            Dictionary with normalized features
        """
        try:
            normalized = {}
            
            # Define normalization ranges for each feature
            ranges = {
                "attempts_per_week": (0, 10),
                "retry_rate": (0, 1),
                "active_days": (0, 7),
                "avg_quiz_time": (0, 600),
                "engagement_regularity": (0, 5),
                "score_improvement_slope": (-50, 50),
                "performance_trend": (-1, 1),
            }
            
            for key, value in features.items():
                if key in ranges:
                    min_val, max_val = ranges[key]
                    normalized[key] = (value - min_val) / (max_val - min_val)
                    # Clip to [0, 1]
                    normalized[key] = max(0, min(1, normalized[key]))
                else:
                    normalized[key] = value
            
            return normalized
        except Exception as e:
            logger.error(f"Error normalizing features: {e}")
            return features
