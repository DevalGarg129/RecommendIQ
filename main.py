"""RecommendIQ Application Entry Point."""

import os

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)
from telegram.request import HTTPXRequest
from dotenv import load_dotenv

from utils.logger import logger
from config import settings

# Import bot handlers
from bot.handlers import (
    start,
    quiz,
    recommend,
    profile,
    recommend_reply,
    report,
    roadmap,
    streak,
)
from bot.handlers import help as help_handler

# Load environment variables
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN", settings.bot_token)


async def handle_message(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
) -> None:
    """Handle general messages."""

    try:
        user_id = update.effective_user.id
        message_text = update.message.text

        logger.info(
            f"Message from user {user_id}: "
            f"{message_text[:50]}"
        )

        await update.message.reply_text(
            f"You said: {message_text}\n\n"
            f"Type /help for available commands."
        )

    except Exception as e:
        logger.error(f"Error handling message: {e}")

        await update.message.reply_text(
            "🔧 An error occurred. Please try again."
        )


def main() -> None:
    """Start the Telegram bot."""

    try:
        # Validate token
        if not BOT_TOKEN:
            logger.error("BOT_TOKEN not found")

            raise ValueError(
                "BOT_TOKEN is required. "
                "Set it in .env file."
            )

        logger.info("Initializing RecommendIQ bot...")

        # Create request configuration
        request = HTTPXRequest(
            connect_timeout=10.0,
            read_timeout=30.0,
            write_timeout=30.0,
            pool_timeout=5.0,
            proxy=None,
        )

        # Create Telegram application
        application = (
            Application.builder()
            .token(BOT_TOKEN)
            .request(request)
            .build()
        )

        # Register command handlers
        logger.info("Registering command handlers...")

        application.add_handler(
            CommandHandler(
                "start",
                start.handle_start
            )
        )

        application.add_handler(
            CommandHandler(
                "quiz",
                quiz.handle_quiz
            )
        )

        application.add_handler(
            CommandHandler(
                "recommend",
                recommend.handle_recommend
            )
        )

        application.add_handler(
            CommandHandler(
                "profile",
                profile.handle_profile
            )
        )

        application.add_handler(
            CommandHandler(
                "report",
                report.handle_report
            )
        )

        application.add_handler(
            CommandHandler(
                "roadmap",
                roadmap.handle_roadmap
            )
        )

        application.add_handler(
            CommandHandler(
                "streak",
                streak.handle_streak
            )
        )

        application.add_handler(
            CommandHandler(
                "help",
                help_handler.handle_help
            )
        )

        # Register message handlers
        logger.info("Registering message handlers...")

        application.add_handler(
            MessageHandler(
                filters.TEXT & ~filters.COMMAND,
                recommend_reply.handle_recommend_reply
                )
            )

        logger.info("\n" + "=" * 50)
        logger.info(
            "RecommendIQ Bot Started Successfully"
        )
        logger.info(
            f"Version: {settings.version}"
        )
        logger.info(
            f"Environment: {settings.environment}"
        )
        logger.info("=" * 50 + "\n")

        # Start bot polling
        application.run_polling(
            allowed_updates=Update.ALL_TYPES
        )

    except KeyboardInterrupt:
        logger.info("Bot stopped by user")

    except Exception as e:
        logger.error(
            f"Fatal error starting bot: {e}"
        )
        raise


if __name__ == "__main__":
    main()