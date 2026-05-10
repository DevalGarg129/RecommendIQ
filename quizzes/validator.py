"""Validate quiz data and responses."""

from typing import Dict, List, Any
from utils.validators import is_valid_quiz_answer, is_valid_score
from utils.logger import logger


class QuizValidator:
    """Validate quiz data."""

    @staticmethod
    def validate_answer(answer: str) -> bool:
        """Validate quiz answer.
        
        Args:
            answer: User's answer
            
        Returns:
            True if valid
        """
        return is_valid_quiz_answer(answer)

    @staticmethod
    def validate_score(score: float) -> bool:
        """Validate quiz score.
        
        Args:
            score: Score value
            
        Returns:
            True if valid
        """
        return is_valid_score(score)

    @staticmethod
    def validate_quiz_structure(quiz: Dict[str, Any]) -> bool:
        """Validate quiz structure.
        
        Args:
            quiz: Quiz dictionary
            
        Returns:
            True if valid structure
        """
        required_fields = ["quiz_id", "user_id", "topic", "started_at"]
        return all(field in quiz for field in required_fields)

    @staticmethod
    def validate_quiz_submission(quiz: Dict[str, Any]) -> Dict[str, Any]:
        """Validate quiz submission completeness.
        
        Args:
            quiz: Quiz dictionary
            
        Returns:
            Validation result dictionary
        """
        result = {"is_valid": True, "errors": []}
        
        try:
            # Check required fields
            if not QuizValidator.validate_quiz_structure(quiz):
                result["is_valid"] = False
                result["errors"].append("Invalid quiz structure")
            
            # Check answers
            if "answers" not in quiz or not quiz["answers"]:
                result["is_valid"] = False
                result["errors"].append("No answers provided")
            
            # Check score
            if "score" in quiz:
                if not QuizValidator.validate_score(quiz["score"]):
                    result["is_valid"] = False
                    result["errors"].append("Invalid score")
            
            return result
        except Exception as e:
            logger.error(f"Error validating quiz: {e}")
            result["is_valid"] = False
            result["errors"].append(str(e))
            return result

    @staticmethod
    def validate_answers_list(answers: List[Dict[str, str]]) -> bool:
        """Validate list of answers.
        
        Args:
            answers: List of answer dictionaries
            
        Returns:
            True if all valid
        """
        try:
            for answer in answers:
                if not isinstance(answer, dict):
                    return False
                if "question_id" not in answer:
                    return False
                if "answer" in answer and not QuizValidator.validate_answer(
                    answer["answer"]
                ):
                    return False
            return True
        except Exception as e:
            logger.error(f"Error validating answers: {e}")
            return False
