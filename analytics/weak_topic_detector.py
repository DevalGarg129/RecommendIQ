"""Detect weak topics and learning gaps."""

from typing import Dict, List, Any
from utils.logger import logger


class WeakTopicDetector:
    """Identify weak topics based on quiz performance."""

    @staticmethod
    def detect_weak_topics(user_id: int, quiz_history: List[Dict]) -> Dict[str, Any]:
        """Identify topics where user performs poorly.
        
        Args:
            user_id: User ID
            quiz_history: List of quiz attempt records
            
        Returns:
            Dictionary with weak topics analysis
        """
        analysis = {
            "user_id": user_id,
            "weak_topics": [],
            "strong_topics": [],
            "average_performance_by_topic": {},
        }
        
        if not quiz_history:
            return analysis
        
        try:
            # Group quizzes by topic
            topic_scores = {}
            
            for quiz in quiz_history:
                topic = quiz.get("topic", "Unknown")
                score = quiz.get("score", 0)
                
                if topic not in topic_scores:
                    topic_scores[topic] = []
                
                topic_scores[topic].append(score)
            
            # Calculate average score per topic
            topic_averages = {}
            for topic, scores in topic_scores.items():
                avg_score = sum(scores) / len(scores) if scores else 0
                topic_averages[topic] = round(avg_score, 2)
                analysis["average_performance_by_topic"][topic] = avg_score
            
            # Identify weak and strong topics
            if topic_averages:
                overall_avg = sum(topic_averages.values()) / len(topic_averages)
                
                weak_threshold = overall_avg - 10  # 10% below average
                strong_threshold = overall_avg + 10  # 10% above average
                
                for topic, avg in sorted(topic_averages.items(), key=lambda x: x[1]):
                    if avg < weak_threshold and len(analysis["weak_topics"]) < 5:
                        analysis["weak_topics"].append(topic)
                    elif avg > strong_threshold and len(analysis["strong_topics"]) < 5:
                        analysis["strong_topics"].append(topic)
            
            return analysis
        except Exception as e:
            logger.error(f"Error detecting weak topics: {e}")
            return analysis

    @staticmethod
    def get_remedial_resources(weak_topics: List[str]) -> Dict[str, List[str]]:
        """Get remedial resource recommendations for weak topics.
        
        Args:
            weak_topics: List of weak topic names
            
        Returns:
            Dictionary of remedial resources by topic
        """
        remedial_resources = {
            "DBMS": [
                "Database Fundamentals Video",
                "SQL Basics Tutorial",
                "Normalization Concepts",
            ],
            "Python": [
                "Python Syntax Primer",
                "Data Types and Collections",
                "Control Flow Exercises",
            ],
            "Algorithms": [
                "Big O Notation Explained",
                "Sorting Algorithm Comparison",
                "Search Algorithm Basics",
            ],
            "Data Structures": [
                "Arrays and Linked Lists",
                "Trees and Graphs",
                "Hash Tables Explained",
            ],
            "Web Development": [
                "HTML Fundamentals",
                "CSS Styling Basics",
                "JavaScript Essentials",
            ],
        }
        
        recommendations = {}
        for topic in weak_topics:
            recommendations[topic] = remedial_resources.get(
                topic, ["General Practice Problems", "Review Notes", "Ask for Help"]
            )
        
        return recommendations
