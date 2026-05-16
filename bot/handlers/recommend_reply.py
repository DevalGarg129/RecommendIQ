"""Handle recommendation follow-up replies."""

from recommendation.topic_recommender import TopicRecommender
from utils.logger import logger


async def handle_recommend_reply(update, context):
    """Handle replies after recommendations."""

    try:
        text = update.message.text.strip()
        recommender = TopicRecommender(context.user_data)

        logger.info(
            f"Recommendation reply received: {text} "
            f"state={recommender.state}"
        )

        if not recommender.has_active_flow():
            await update.message.reply_text(
                "No active recommendation session found. "
                "Send /recommend to begin a new guided recommendation flow."
            )
            return

        response = recommender.process_input(text)
        await update.message.reply_text(response)

    except Exception as e:
        logger.error(f"Error in recommendation reply handler: {e}")
        await update.message.reply_text(
            "Error processing your recommendation reply. Please try again."
        )