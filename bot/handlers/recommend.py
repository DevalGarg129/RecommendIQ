"""Handle /recommend command."""

from services.user_service import UserService
from utils.logger import logger
from recommendation.topic_recommender import TopicRecommender


async def handle_recommend(update, context):
    """Handle recommendation command and start the menu flow.
    
    Args:
        update: Telegram update
        context: Telegram context
    """
    try:
        user_id = update.effective_user.id
        
        user = UserService.get_user(user_id)
        if not user:
            await update.message.reply_text("Please start with /start first.")
            return

        recommender = TopicRecommender(context.user_data)
        response = recommender.start_flow()

        logger.info(
            f"Recommendation flow started for user {user_id}: "
            f"stage={recommender.state.get('stage')}"
        )

        await update.message.reply_text(response)
    except Exception as e:
        logger.error(f"Error in recommend handler: {e}")
        await update.message.reply_text(
            "Error starting recommendation flow. Please try again."
        )
