"""User profile and account management service."""

from typing import Dict, List, Any
from datetime import datetime
from utils.json_manager import JSONManager
from utils.logger import logger
from config import USERS_DB
import uuid


class UserService:
    """Manage user profiles and accounts."""

    @staticmethod
    def create_user(user_id: int, name: str, email: str = "") -> Dict[str, Any]:
        """Create new user profile.
        
        Args:
            user_id: Telegram user ID
            name: User's name
            email: User's email
            
        Returns:
            User profile dictionary
        """
        try:
            user = {
                "user_id": user_id,
                "name": name,
                "email": email,
                "created_at": datetime.now().isoformat(),
                "quizzes_completed": 0,
                "predicted_grade": "C",
                "current_tier": 3,
                "total_score": 0,
            }
            
            users = JSONManager.read_json(USERS_DB)
            if not isinstance(users, dict):
                users = {}
            
            users[str(user_id)] = user
            JSONManager.write_json(USERS_DB, users)
            
            logger.info(f"User {user_id} created")
            return user
        except Exception as e:
            logger.error(f"Error creating user: {e}")
            return {}

    @staticmethod
    def get_user(user_id: int) -> Dict[str, Any]:
        """Get user profile.
        
        Args:
            user_id: User ID
            
        Returns:
            User profile dictionary
        """
        try:
            users = JSONManager.read_json(USERS_DB)
            if isinstance(users, dict):
                return users.get(str(user_id), {})
            return {}
        except Exception as e:
            logger.error(f"Error getting user: {e}")
            return {}

    @staticmethod
    def update_user(user_id: int, updates: Dict[str, Any]) -> bool:
        """Update user profile.
        
        Args:
            user_id: User ID
            updates: Dictionary of updates
            
        Returns:
            True if successful
        """
        try:
            users = JSONManager.read_json(USERS_DB)
            if not isinstance(users, dict):
                users = {}
            
            if str(user_id) in users:
                users[str(user_id)].update(updates)
                return JSONManager.write_json(USERS_DB, users)
            return False
        except Exception as e:
            logger.error(f"Error updating user: {e}")
            return False

    @staticmethod
    def user_exists(user_id: int) -> bool:
        """Check if user exists.
        
        Args:
            user_id: User ID
            
        Returns:
            True if exists
        """
        user = UserService.get_user(user_id)
        return bool(user)

    @staticmethod
    def increment_quiz_count(user_id: int) -> bool:
        """Increment quiz completion count.
        
        Args:
            user_id: User ID
            
        Returns:
            True if successful
        """
        try:
            user = UserService.get_user(user_id)
            if user:
                user["quizzes_completed"] = user.get("quizzes_completed", 0) + 1
                return UserService.update_user(user_id, user)
            return False
        except Exception as e:
            logger.error(f"Error incrementing quiz count: {e}")
            return False

    @staticmethod
    def get_all_users() -> List[Dict[str, Any]]:
        """Get all users.
        
        Returns:
            List of user dictionaries
        """
        try:
            users = JSONManager.read_json(USERS_DB)
            if isinstance(users, dict):
                return list(users.values())
            return []
        except Exception as e:
            logger.error(f"Error getting all users: {e}")
            return []
