"""Stateful recommendation menu router and prompt builder."""

from typing import Dict, Any, Optional

from utils.logger import logger
from recommendation.roadmap_data import (
    MAIN_MENU_OPTIONS,
    MENU_HINTS,
    RECOMMENDATION_TOPICS,
)


class TopicRecommender:
    """Manage recommendation menu state and routing."""

    STATE_KEY = "recommendation_state"
    BACK_COMMANDS = {"back", "b", "prev", "previous"}
    MENU_COMMANDS = {"menu", "start", "restart", "recommend"}

    def __init__(self, user_data: Dict[str, Any]):
        self.user_data = user_data
        self.state = self.user_data.setdefault(
            self.STATE_KEY,
            {
                "stage": "idle",
                "category": None,
                "subtopic": None,
            },
        )
        self._stage_handlers = {
            "main": self._handle_main_stage,
            "category": self._handle_category_stage,
            "detail": self._handle_detail_stage,
        }

    def start_flow(self) -> str:
        """Reset recommendation flow state and return the main menu prompt."""
        self.state.update({"stage": "main", "category": None, "subtopic": None})
        self._log_state("start_flow")
        return self._render_main_menu()

    def has_active_flow(self) -> bool:
        """Return True when the recommendation flow is currently active."""
        return self.state.get("stage") in self._stage_handlers

    def process_input(self, text: str) -> str:
        """Process a user reply based on the current menu stage."""
        text = text.strip().lower()

        if text in self.MENU_COMMANDS:
            return self.start_flow()

        if text in self.BACK_COMMANDS:
            return self._navigate_back()

        stage = self.state.get("stage", "idle")
        handler = self._stage_handlers.get(stage, self._handle_idle_stage)
        return handler(text)

    def _handle_idle_stage(self, text: str) -> str:
        return (
            "No active recommendation session found. "
            "Send /recommend to begin a new personalized recommendation flow."
        )

    def _handle_main_stage(self, text: str) -> str:
        choice = self._parse_main_choice(text)
        if not choice:
            return self._invalid_response("main")

        self.state.update({"stage": "category", "category": choice, "subtopic": None})
        self._log_state("selected_main_category")
        return self._render_category_menu(choice)

    def _handle_category_stage(self, text: str) -> str:
        category_key = self.state.get("category")
        if not category_key or category_key not in RECOMMENDATION_TOPICS:
            return self.start_flow()

        subtopic = self._parse_subtopic_choice(category_key, text)
        if not subtopic:
            return self._invalid_response("category")

        self.state.update({"stage": "detail", "subtopic": subtopic})
        self._log_state("selected_subtopic")
        return self._render_subtopic_detail(category_key, subtopic)

    def _handle_detail_stage(self, text: str) -> str:
        return (
            "You are viewing a detailed subtopic recommendation."
            " Reply BACK to choose another subtopic, MENU to restart, or /recommend to reset."
        )

    def _render_main_menu(self) -> str:
        lines = [
            "📌 RecommendIQ Learning Menu",
            "Please choose a topic category:",
        ]
        for option_number, topic_key in MAIN_MENU_OPTIONS:
            topic = RECOMMENDATION_TOPICS[topic_key]
            lines.append(f"{option_number}. {topic['label']}")

        lines.append("")
        lines.append(MENU_HINTS["main"])
        return "\n".join(lines)

    def _render_category_menu(self, category_key: str) -> str:
        topic = RECOMMENDATION_TOPICS[category_key]
        lines = [
            f"📚 {topic['label']}",
            topic["description"],
            "",
            "Choose a subtopic:",
        ]

        for index, (subtopic_key, subtopic) in enumerate(topic["subtopics"].items(), start=1):
            lines.append(f"{index}. {subtopic['label']}")

        lines.append("")
        lines.append(MENU_HINTS["category"])
        lines.append("Type BACK to return to category selection.")
        return "\n".join(lines)

    def _render_subtopic_detail(self, category_key: str, subtopic_key: str) -> str:
        topic = RECOMMENDATION_TOPICS[category_key]
        subtopic = topic["subtopics"][subtopic_key]
        lines = [
            f"✅ {topic['label']} > {subtopic['label']}",
            subtopic["description"],
            "",
            "Recommended resources:",
        ]

        for index, resource in enumerate(subtopic["resources"], start=1):
            lines.append(f"{index}. {resource}")

        lines.append("")
        lines.append("Reply BACK to choose another subtopic.")
        lines.append("Reply MENU to return to the main topic menu.")
        return "\n".join(lines)

    def _parse_main_choice(self, text: str) -> Optional[str]:
        normalized = text.strip().lower()
        for option_number, topic_key in MAIN_MENU_OPTIONS:
            topic = RECOMMENDATION_TOPICS[topic_key]
            if normalized == option_number:
                return topic_key
            if normalized == topic_key.replace("_", " "):
                return topic_key
            if normalized == topic["label"].lower():
                return topic_key
        if normalized == "ml":
            return "machine_learning"
        if normalized in {"system", "system design"}:
            return "system_design"
        return None

    def _parse_subtopic_choice(self, category_key: str, text: str) -> Optional[str]:
        normalized = text.strip().lower()
        topic = RECOMMENDATION_TOPICS.get(category_key)
        if not topic:
            return None

        subtopics = list(topic["subtopics"].items())
        for index, (subtopic_key, subtopic_data) in enumerate(subtopics, start=1):
            if normalized == str(index):
                return subtopic_key
            if normalized == subtopic_key.replace("_", " "):
                return subtopic_key
            if normalized == subtopic_data["label"].lower():
                return subtopic_key

        return None

    def _invalid_response(self, stage: str) -> str:
        if stage == "main":
            return (
                "❌ Invalid topic selection.\n\n" + self._render_main_menu()
            )

        if stage == "category":
            category_key = self.state.get("category")
            if category_key and category_key in RECOMMENDATION_TOPICS:
                return (
                    "❌ Invalid subtopic selection.\n\n"
                    + self._render_category_menu(category_key)
                )

        return (
            "❌ Invalid selection. Reply BACK to return to the previous menu "
            "or MENU to restart the recommendation flow."
        )

    def _navigate_back(self) -> str:
        stage = self.state.get("stage")
        if stage == "detail":
            self.state["stage"] = "category"
            self.state["subtopic"] = None
            self._log_state("navigate_back_to_category")
            return self._render_category_menu(self.state["category"])

        if stage == "category":
            self.state.update({"stage": "main", "category": None, "subtopic": None})
            self._log_state("navigate_back_to_main")
            return self._render_main_menu()

        return self.start_flow()

    def _log_state(self, action: str) -> None:
        logger.info(
            f"Recommendation state transition: {action} -> "
            f"stage={self.state.get('stage')} "
            f"category={self.state.get('category')} "
            f"subtopic={self.state.get('subtopic')}"
        )
