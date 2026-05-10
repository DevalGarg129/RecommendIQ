"""Coordinate quiz operations."""

from typing import Dict, List, Any
from quizzes.quiz_manager import QuizManager
from quizzes.scoring import QuizScorer
from quizzes.timer import QuizTimer
from quizzes.validator import QuizValidator
from utils.logger import logger


class QuizService:
    """Coordinate quiz operations."""

    @staticmethod
    def start_quiz(user_id: int, topic: str) -> Dict[str, Any]:
        """Start new quiz.
        
        Args:
            user_id: User ID
            topic: Quiz topic
            
        Returns:
            Quiz dictionary
        """
        try:
            quiz = QuizManager.start_quiz(user_id, topic)
            quiz["timer"] = QuizTimer.create_timer()
            return quiz
        except Exception as e:
            logger.error(f"Error starting quiz: {e}")
            return {}

    @staticmethod
    def submit_answer(quiz: Dict, question_id: str, answer: str) -> bool:
        """Submit answer to quiz.
        
        Args:
            quiz: Quiz dictionary
            question_id: Question ID
            answer: User's answer
            
        Returns:
            True if successful
        """
        try:
            if not QuizValidator.validate_answer(answer):
                return False
            
            QuizManager.submit_answer(quiz, question_id, answer)
            return True
        except Exception as e:
            logger.error(f"Error submitting answer: {e}")
            return False

    @staticmethod
    def complete_quiz(quiz: Dict, correct_answers: Dict) -> Dict[str, Any]:
        """Complete quiz and calculate score.
        
        Args:
            quiz: Quiz dictionary
            correct_answers: Correct answers
            
        Returns:
            Completed quiz with score
        """
        try:
            score = QuizScorer.calculate_score(quiz.get("answers", []), correct_answers)
            quiz["score"] = score
            quiz["grade"] = QuizScorer.get_grade_from_score(score)
            quiz["feedback"] = QuizScorer.provide_feedback(score, quiz.get("answers", []))
            
            return QuizManager.complete_quiz(quiz)
        except Exception as e:
            logger.error(f"Error completing quiz: {e}")
            return quiz
