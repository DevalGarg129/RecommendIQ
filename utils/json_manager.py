"""Centralized JSON database operations."""

import json
import os
from typing import Any, Dict, List
from pathlib import Path
from utils.logger import logger


class JSONManager:
    """Manage JSON file operations with error handling."""

    @staticmethod
    def read_json(file_path: Path) -> Any:
        """Read JSON file and return data.
        
        Args:
            file_path: Path to JSON file
            
        Returns:
            Parsed JSON data or empty dict/list if file doesn't exist
        """
        try:
            if not file_path.exists():
                logger.info(f"File {file_path} does not exist. Returning empty structure.")
                return {} if file_path.name.endswith("users.json") else []
            
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
            return data
        except Exception as e:
            logger.error(f"Error reading {file_path}: {e}")
            return {} if file_path.name.endswith("users.json") else []

    @staticmethod
    def write_json(file_path: Path, data: Any) -> bool:
        """Write data to JSON file.
        
        Args:
            file_path: Path to JSON file
            data: Data to write
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Create parent directory if it doesn't exist
            file_path.parent.mkdir(parents=True, exist_ok=True)
            
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            logger.error(f"Error writing to {file_path}: {e}")
            return False

    @staticmethod
    def update_json(file_path: Path, updates: Dict) -> bool:
        """Update specific fields in JSON file.
        
        Args:
            file_path: Path to JSON file
            updates: Dictionary of updates
            
        Returns:
            True if successful, False otherwise
        """
        try:
            data = JSONManager.read_json(file_path)
            if isinstance(data, dict):
                data.update(updates)
                return JSONManager.write_json(file_path, data)
            return False
        except Exception as e:
            logger.error(f"Error updating {file_path}: {e}")
            return False

    @staticmethod
    def append_to_json(file_path: Path, item: Dict) -> bool:
        """Append item to JSON list.
        
        Args:
            file_path: Path to JSON file
            item: Item to append
            
        Returns:
            True if successful, False otherwise
        """
        try:
            data = JSONManager.read_json(file_path)
            if isinstance(data, list):
                data.append(item)
                return JSONManager.write_json(file_path, data)
            return False
        except Exception as e:
            logger.error(f"Error appending to {file_path}: {e}")
            return False

    @staticmethod
    def get_by_id(file_path: Path, item_id: str) -> Any:
        """Get item from JSON by ID (for dict-based files).
        
        Args:
            file_path: Path to JSON file
            item_id: ID to search for
            
        Returns:
            Item if found, None otherwise
        """
        try:
            data = JSONManager.read_json(file_path)
            if isinstance(data, dict):
                return data.get(item_id)
            return None
        except Exception as e:
            logger.error(f"Error getting item {item_id} from {file_path}: {e}")
            return None

    @staticmethod
    def delete_by_id(file_path: Path, item_id: str) -> bool:
        """Delete item from JSON by ID.
        
        Args:
            file_path: Path to JSON file
            item_id: ID to delete
            
        Returns:
            True if successful, False otherwise
        """
        try:
            data = JSONManager.read_json(file_path)
            if isinstance(data, dict) and item_id in data:
                del data[item_id]
                return JSONManager.write_json(file_path, data)
            return False
        except Exception as e:
            logger.error(f"Error deleting item {item_id} from {file_path}: {e}")
            return False
