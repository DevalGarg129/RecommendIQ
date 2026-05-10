"""Track user learning progression."""

from typing import Dict, List, Any
from utils.helpers import calculate_trend
from utils.logger import logger


class ProgressionTracker:
    """Track learning progression and performance trends."""

    @staticmethod
    def track_progression(user_id: int, quiz_scores: List[float]) -> Dict[str, Any]:
        """Calculate progression metrics.
        
        Args:
            user_id: User ID
            quiz_scores: List of quiz scores in chronological order
            
        Returns:
            Dictionary with progression metrics
        """
        metrics = {
            "user_id": user_id,
            "highest_score": 0,
            "lowest_score": 0,
            "average_score": 0.0,
            "score_improvement_slope": 0.0,
            "performance_trend": "plateau",
        }
        
        if not quiz_scores:
            return metrics
        
        metrics["highest_score"] = max(quiz_scores)
        metrics["lowest_score"] = min(quiz_scores)
        metrics["average_score"] = round(sum(quiz_scores) / len(quiz_scores), 2)
        
        # Calculate improvement slope
        if len(quiz_scores) >= 2:
            first_half_avg = sum(quiz_scores[:len(quiz_scores)//2]) / (len(quiz_scores)//2)
            second_half_avg = sum(quiz_scores[len(quiz_scores)//2:]) / (len(quiz_scores) - len(quiz_scores)//2)
            metrics["score_improvement_slope"] = round(second_half_avg - first_half_avg, 2)
        
        # Determine trend
        metrics["performance_trend"] = calculate_trend(quiz_scores)
        
        return metrics

    @staticmethod
    def get_learning_pace(quiz_history: List[Dict]) -> str:
        """Determine learning pace based on quiz history.
        
        Args:
            quiz_history: List of quiz attempt records
            
        Returns:
            Learning pace: 'slow', 'moderate', or 'fast'
        """
        try:
            if not quiz_history:
                return "unknown"
            
            # Calculate average time per quiz
            times = [q.get("time_spent", 0) for q in quiz_history if "time_spent" in q]
            
            if not times:
                return "unknown"
            
            avg_time = sum(times) / len(times)
            
            if avg_time < 120:  # Less than 2 minutes
                return "fast"
            elif avg_time > 300:  # More than 5 minutes
                return "slow"
            else:
                return "moderate"
        except Exception as e:
            logger.error(f"Error calculating learning pace: {e}")
            return "unknown"

    @staticmethod
    def get_improvement_status(recent_scores: List[float], previous_scores: List[float]) -> str:
        """Compare recent performance with previous performance.
        
        Args:
            recent_scores: Recent quiz scores
            previous_scores: Previous quiz scores
            
        Returns:
            Status: 'improving', 'stable', or 'declining'
        """
        try:
            if not recent_scores or not previous_scores:
                return "unknown"
            
            recent_avg = sum(recent_scores) / len(recent_scores)
            previous_avg = sum(previous_scores) / len(previous_scores)
            
            diff = recent_avg - previous_avg
            
            if diff > 5:
                return "improving"
            elif diff < -5:
                return "declining"
            else:
                return "stable"
        except Exception as e:
            logger.error(f"Error calculating improvement status: {e}")
            return "unknown"
