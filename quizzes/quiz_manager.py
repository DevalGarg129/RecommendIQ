"""Manage quiz flow and lifecycle."""

from typing import Dict, List, Any
from datetime import datetime
import random
import uuid

from utils.json_manager import JSONManager
from utils.logger import logger

from config import (
    QUIZ_HISTORY_DB,
    QUIZZES_DB,
)


class QuizManager:
    """Manage quiz operations."""

    @staticmethod
    def start_quiz(
        user_id: int,
        topic: str
    ) -> Dict[str, Any]:
        """Start a new quiz."""

        try:

            quizzes = JSONManager.read_json(
                QUIZZES_DB
            )

            # Find topic quiz
            selected_quiz = None

            if isinstance(quizzes, dict):

                for quiz in quizzes.values():

                    if (
                        quiz.get("topic")
                        == topic
                    ):
                        selected_quiz = quiz
                        break

            if not selected_quiz:

                logger.warning(
                    f"No quiz found for topic: {topic}"
                )

                return {}

            quiz_id = str(uuid.uuid4())

            quiz = {
                "quiz_id": quiz_id,
                "user_id": user_id,
                "topic": topic,
                "difficulty": selected_quiz.get(
                    "difficulty"
                ),
                "questions": selected_quiz.get(
                    "questions",
                    []
                ),
                "current_question": 0,
                "answers": [],
                "score": 0,
                "total_questions": len(
                    selected_quiz.get(
                        "questions",
                        []
                    )
                ),
                "started_at": datetime.now()
                .isoformat(),
                "status": "in_progress",
            }

            logger.info(
                f"Quiz started for user {user_id}"
            )

            return quiz

        except Exception as e:

            logger.error(
                f"Error starting quiz: {e}"
            )

            return {}

    @staticmethod
    def get_current_question(
        quiz: Dict
    ) -> Dict[str, Any]:
        """Get current quiz question."""

        try:

            index = quiz.get(
                "current_question",
                0
            )

            questions = quiz.get(
                "questions",
                []
            )

            if index >= len(questions):
                return {}

            return questions[index]

        except Exception as e:

            logger.error(
                f"Error getting question: {e}"
            )

            return {}

    @staticmethod
    def submit_answer(
        quiz: Dict,
        answer: str
    ) -> Dict[str, Any]:
        """Submit answer."""

        try:

            current_question = (
                QuizManager.get_current_question(
                    quiz
                )
            )

            if not current_question:
                return quiz

            correct_answer = current_question.get(
                "answer"
            )

            is_correct = (
                answer == correct_answer
            )

            # Update score
            if is_correct:
                quiz["score"] += 1

            answer_record = {
                "question_id":
                    current_question.get("id"),

                "question":
                    current_question.get(
                        "question"
                    ),

                "selected_answer":
                    answer,

                "correct_answer":
                    correct_answer,

                "is_correct":
                    is_correct,

                "submitted_at":
                    datetime.now().isoformat(),
            }

            quiz["answers"].append(
                answer_record
            )

            # Move to next question
            quiz["current_question"] += 1

            return quiz

        except Exception as e:

            logger.error(
                f"Error submitting answer: {e}"
            )

            return quiz

    @staticmethod
    def is_quiz_completed(
        quiz: Dict
    ) -> bool:
        """Check quiz completion."""

        return (
            quiz.get(
                "current_question",
                0
            )
            >= quiz.get(
                "total_questions",
                0
            )
        )

    @staticmethod
    def complete_quiz(
        quiz: Dict
    ) -> Dict[str, Any]:
        """Complete quiz."""

        try:

            quiz["completed_at"] = (
                datetime.now().isoformat()
            )

            quiz["status"] = "completed"

            total_questions = quiz.get(
                "total_questions",
                1
            )

            score = quiz.get(
                "score",
                0
            )

            percentage = (
                score / total_questions
            ) * 100

            quiz["percentage"] = round(
                percentage,
                2
            )

            # Save history
            history = JSONManager.read_json(
                QUIZ_HISTORY_DB
            )

            if not isinstance(
                history,
                list
            ):
                history = []

            history.append(quiz)

            JSONManager.write_json(
                QUIZ_HISTORY_DB,
                history
            )

            logger.info(
                f"Quiz completed for user "
                f"{quiz.get('user_id')}"
            )

            return quiz

        except Exception as e:

            logger.error(
                f"Error completing quiz: {e}"
            )

            return quiz

    @staticmethod
    def get_user_quizzes(
        user_id: int
    ) -> List[Dict]:
        """Get user quizzes."""

        try:

            history = JSONManager.read_json(
                QUIZ_HISTORY_DB
            )

            if not isinstance(
                history,
                list
            ):
                return []

            return [
                q for q in history
                if q.get("user_id")
                == user_id
            ]

        except Exception as e:

            logger.error(
                f"Error retrieving quizzes: {e}"
            )

            return []

    @staticmethod
    def get_quiz_statistics(
        user_id: int
    ) -> Dict[str, Any]:
        """Calculate quiz statistics."""

        try:

            quizzes = (
                QuizManager.get_user_quizzes(
                    user_id
                )
            )

            if not quizzes:

                return {
                    "total_quizzes": 0,
                    "average_score": 0,
                    "highest_score": 0,
                    "lowest_score": 0,
                }

            scores = [
                q.get("percentage", 0)
                for q in quizzes
            ]

            return {
                "total_quizzes":
                    len(quizzes),

                "average_score":
                    round(
                        sum(scores)
                        / len(scores),
                        2
                    ),

                "highest_score":
                    max(scores),

                "lowest_score":
                    min(scores),
            }

        except Exception as e:

            logger.error(
                f"Error calculating stats: {e}"
            )

            return {}