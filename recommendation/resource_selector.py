"""Select personalized learning resources."""

from typing import List, Dict, Any
from utils.json_manager import JSONManager
from utils.logger import logger
from config import (
    TIER1_RESOURCES,
    TIER2_RESOURCES,
    TIER3_RESOURCES,
    TIER4_RESOURCES,
    TIER5_RESOURCES,
    MIN_RECOMMENDATIONS,
    MAX_RECOMMENDATIONS,
)


class ResourceSelector:
    """Select personalized resources based on tier."""

    TIER_RESOURCES_MAP = {
        1: TIER1_RESOURCES,
        2: TIER2_RESOURCES,
        3: TIER3_RESOURCES,
        4: TIER4_RESOURCES,
        5: TIER5_RESOURCES,
    }

    @staticmethod
    def select_resources(tier: int, count: int = 4) -> List[Dict[str, Any]]:
        """Select resources for a tier.
        
        Args:
            tier: Tier number (1-5)
            count: Number of resources to select
            
        Returns:
            List of resource dictionaries
        """
        try:
            resource_path = ResourceSelector.TIER_RESOURCES_MAP.get(tier)
            if not resource_path:
                return []
            
            resources = JSONManager.read_json(resource_path)
            if not isinstance(resources, list):
                resources = []
            
            # Ensure count is within bounds
            count = max(MIN_RECOMMENDATIONS, min(count, MAX_RECOMMENDATIONS))
            
            # Return limited resources
            return resources[:count]
        except Exception as e:
            logger.error(f"Error selecting resources: {e}")
            return []

    @staticmethod
    def select_resources_for_topic(
        topic: str, tier: int, count: int = 4
    ) -> List[Dict[str, Any]]:
        """Select resources for specific topic and tier.
        
        Args:
            topic: Topic name
            tier: Tier number (1-5)
            count: Number of resources
            
        Returns:
            List of resource dictionaries
        """
        try:
            resources = ResourceSelector.select_resources(tier, count)
            
            # Filter by topic
            topic_resources = [
                r for r in resources if r.get("topic") == topic
            ]
            
            # If not enough topic resources, add general resources
            if len(topic_resources) < count:
                remaining = resources[:count - len(topic_resources)]
                topic_resources.extend(remaining)
            
            return topic_resources[:count]
        except Exception as e:
            logger.error(f"Error selecting topic resources: {e}")
            return []

    @staticmethod
    def get_resource_by_id(resource_id: str, tier: int) -> Dict[str, Any]:
        """Get specific resource.
        
        Args:
            resource_id: Resource ID
            tier: Tier number
            
        Returns:
            Resource dictionary
        """
        try:
            resources = ResourceSelector.select_resources(tier, 1000)
            for resource in resources:
                if resource.get("id") == resource_id:
                    return resource
            return {}
        except Exception as e:
            logger.error(f"Error getting resource: {e}")
            return {}

    @staticmethod
    def get_resources_by_difficulty(
        tier: int, difficulty: str
    ) -> List[Dict[str, Any]]:
        """Get resources by difficulty level.
        
        Args:
            tier: Tier number
            difficulty: Difficulty level
            
        Returns:
            List of resources
        """
        try:
            resources = ResourceSelector.select_resources(tier, 1000)
            return [r for r in resources if r.get("difficulty") == difficulty]
        except Exception as e:
            logger.error(f"Error getting resources by difficulty: {e}")
            return []
