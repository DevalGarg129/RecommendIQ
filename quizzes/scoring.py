"""Quiz scoring logic."""

from typing import Dict, List, Any
from utils.helpers import score_to_grade
from utils.logger import logger


class QuizScorer:
    """Score quiz responses."""

    @staticmethod
    def calculate_score(answers: List[Dict[str, str]], correct_answers: Dict) -> float:
        """Calculate quiz score.
        
        Args:
            answers: List of user answers
            correct_answers: Dictionary of correct answers
            
        Returns:
            Score as percentage (0-100)
        """
        try:
            if not answers or not correct_answers:
                return 0.0
            
            correct_count = 0
            
            for answer in answers:
                question_id = answer.get("question_id")
                user_answer = answer.get("answer")
                
                if question_id in correct_answers:
                    if user_answer == correct_answers[question_id]:
                        correct_count += 1
            
            percentage = (correct_count / len(answers)) * 100
            return round(percentage, 2)
        except Exception as e:
            logger.error(f"Error calculating score: {e}")
            return 0.0

    @staticmethod
    def get_grade_from_score(score: float) -> str:
        """Convert score to letter grade.
        
        Args:
            score: Percentage score
            
        Returns:
            Letter grade (A-E)
        """
        return score_to_grade(score)

    @staticmethod
    def provide_feedback(score: float, answers: List[Dict]) -> str:
        """Generate feedback based on performance.
        
        Args:
            score: Quiz score
            answers: List of answers
            
        Returns:
            Feedback message
        """
        try:
            grade = QuizScorer.get_grade_from_score(score)
            
            feedback_map = {
                "A": f"🌟 Excellent! You scored {score}%. Keep up the great work!",
                "B": f"👍 Good job! You scored {score}%. Review weak areas.",
                "C": f"📚 Average performance at {score}%. Practice more.",
                "D": f"⚠️  Below average at {score}%. More study needed.",
                "E": f"❌ Score {score}%. Review fundamentals.",
            }
            
            return feedback_map.get(grade, f"Your score: {score}%")
        except Exception as e:
            logger.error(f"Error providing feedback: {e}")
            return "Score recorded."

    @staticmethod
    def analyze_performance(quiz_data: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze performance details.
        
        Args:
            quiz_data: Quiz data dictionary
            
        Returns:
            Performance analysis dictionary
        """
        try:
            analysis = {
                "total_questions": len(quiz_data.get("answers", [])),
                "correct_answers": 0,
                "incorrect_answers": 0,
                "skipped": 0,
                "time_spent": quiz_data.get("time_spent", 0),
            }
            
            for answer in quiz_data.get("answers", []):
                if answer.get("answer"):
                    analysis["correct_answers"] += 1
                else:
                    analysis["skipped"] += 1
            
            analysis["incorrect_answers"] = (
                analysis["total_questions"]
                - analysis["correct_answers"]
                - analysis["skipped"]
            )
            
            return analysis
        except Exception as e:
            logger.error(f"Error analyzing performance: {e}")
            return {}
