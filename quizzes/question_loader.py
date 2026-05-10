"""Load quiz questions from database."""

from typing import Dict, List, Any

from utils.json_manager import JSONManager
from utils.logger import logger
from config import QUIZZES_DB


class QuestionLoader:
    """Load quiz questions."""

    @staticmethod
    def load_questions(topic: str) -> List[Dict[str, Any]]:
        """Load questions for a topic."""

        try:
            quizzes = JSONManager.read_json(QUIZZES_DB)

            questions = []

            # If quizzes stored as list
            if isinstance(quizzes, list):

                topic_quizzes = [
                    q for q in quizzes
                    if q.get("topic") == topic
                ]

            # If quizzes stored as dictionary
            elif isinstance(quizzes, dict):

                topic_quizzes = [
                    q for q in quizzes.values()
                    if q.get("topic") == topic
                ]

            else:
                return []

            # Flatten questions
            for quiz in topic_quizzes:
                questions.extend(
                    quiz.get("questions", [])
                )

            logger.info(
                f"Loaded {len(questions)} questions "
                f"for topic: {topic}"
            )

            return questions

        except Exception as e:
            logger.error(
                f"Error loading questions: {e}"
            )
            return []

    @staticmethod
    def get_all_topics() -> List[str]:
        """Get all available topics."""

        try:
            quizzes = JSONManager.read_json(QUIZZES_DB)

            if isinstance(quizzes, list):

                topics = set(
                    q.get("topic")
                    for q in quizzes
                    if "topic" in q
                )

            elif isinstance(quizzes, dict):

                topics = set(
                    quiz.get("topic")
                    for quiz in quizzes.values()
                    if isinstance(quiz, dict)
                    and "topic" in quiz
                )

            else:
                return []

            return sorted(list(topics))

        except Exception as e:
            logger.error(
                f"Error loading topics: {e}"
            )
            return []

    @staticmethod
    def get_question_by_id(
        question_id: int
    ) -> Dict[str, Any]:
        """Get question by ID."""

        try:
            quizzes = JSONManager.read_json(QUIZZES_DB)

            if isinstance(quizzes, list):
                quiz_items = quizzes

            elif isinstance(quizzes, dict):
                quiz_items = quizzes.values()

            else:
                return {}

            for quiz in quiz_items:

                for question in quiz.get(
                    "questions",
                    []
                ):

                    if question.get("id") == question_id:
                        return question

            return {}

        except Exception as e:
            logger.error(
                f"Error getting question: {e}"
            )
            return {}

    @staticmethod
    def validate_question(
        question: Dict
    ) -> bool:
        """Validate question structure."""

        required_fields = [
            "id",
            "question",
            "options",
            "answer",
        ]

        return all(
            field in question
            for field in required_fields
        )