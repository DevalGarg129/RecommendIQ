"""Handle quiz flow."""

from telegram import Update
from telegram.ext import ContextTypes

from quizzes.question_loader import (
    QuestionLoader
)

from quizzes.quiz_manager import (
    QuizManager
)

from utils.logger import logger


# Store active quiz sessions
ACTIVE_QUIZZES = {}

# Store pending topic selection
PENDING_TOPICS = {}


async def handle_quiz(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    """Handle /quiz command."""

    try:

        user_id = update.effective_user.id

        topics = (
            QuestionLoader.get_all_topics()
        )

        if not topics:

            await update.message.reply_text(
                "❌ No quizzes available."
            )

            return

        # Save pending topics
        PENDING_TOPICS[user_id] = topics

        message = (
            "📚 Available Quiz Topics\n\n"
        )

        for idx, topic in enumerate(
            topics,
            start=1
        ):

            message += (
                f"{idx}. {topic}\n"
            )

        message += (
            "\nReply with topic number."
        )

        await update.message.reply_text(
            message
        )

        logger.info(
            f"Quiz command from user "
            f"{user_id}"
        )

    except Exception as e:

        logger.error(
            f"Error in quiz handler: {e}"
        )

        await update.message.reply_text(
            "🔧 Error starting quiz."
        )


async def handle_quiz_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    """Handle quiz messages."""

    try:

        user_id = update.effective_user.id

        text = update.message.text.strip()

        # TOPIC SELECTION
        if user_id in PENDING_TOPICS:

            topics = PENDING_TOPICS[user_id]

            if not text.isdigit():

                await update.message.reply_text(
                    "❌ Enter valid topic number."
                )

                return

            topic_index = int(text) - 1

            if (
                topic_index < 0
                or topic_index >= len(topics)
            ):

                await update.message.reply_text(
                    "❌ Invalid topic number."
                )

                return

            selected_topic = (
                topics[topic_index]
            )

            # Start quiz
            quiz = QuizManager.start_quiz(
                user_id=user_id,
                topic=selected_topic,
            )

            if not quiz:

                await update.message.reply_text(
                    "❌ Failed to start quiz."
                )

                return

            ACTIVE_QUIZZES[user_id] = quiz

            del PENDING_TOPICS[user_id]

            question = (
                QuizManager.get_current_question(
                    quiz
                )
            )

            if not question:

                await update.message.reply_text(
                    "❌ No questions found."
                )

                return

            options_text = "\n".join([
                f"{idx + 1}. {option}"
                for idx, option in enumerate(
                    question.get(
                        "options",
                        []
                    )
                )
            ])

            await update.message.reply_text(
                f"📚 Topic: "
                f"{selected_topic}\n\n"

                f"❓ "
                f"{question.get('question')}\n\n"

                f"{options_text}\n\n"

                f"Reply with exact answer."
            )

            return

        # QUIZ ANSWER FLOW
        if user_id in ACTIVE_QUIZZES:

            quiz = ACTIVE_QUIZZES[user_id]

            quiz = QuizManager.submit_answer(
                quiz,
                text,
            )

            # Quiz complete
            if (
                QuizManager.is_quiz_completed(
                    quiz
                )
            ):

                completed_quiz = (
                    QuizManager.complete_quiz(
                        quiz
                    )
                )

                await update.message.reply_text(
                    f"✅ Quiz Completed!\n\n"

                    f"🎯 Score: "
                    f"{completed_quiz.get('score')} / "
                    f"{completed_quiz.get('total_questions')}\n"

                    f"📈 Percentage: "
                    f"{completed_quiz.get('percentage')}%"
                )

                del ACTIVE_QUIZZES[user_id]

                return

            # Next question
            next_question = (
                QuizManager.get_current_question(
                    quiz
                )
            )

            options_text = "\n".join([
                f"{idx + 1}. {option}"
                for idx, option in enumerate(
                    next_question.get(
                        "options",
                        []
                    )
                )
            ])

            await update.message.reply_text(
                f"❓ "
                f"{next_question.get('question')}\n\n"

                f"{options_text}"
            )

    except Exception as e:

        logger.error(
            f"Error handling quiz message: {e}"
        )

        await update.message.reply_text(
            "🔧 Quiz processing failed."
        )