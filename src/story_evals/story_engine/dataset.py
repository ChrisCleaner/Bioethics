"""Dataset management for story-based evaluations."""

import json
import os
from pathlib import Path
from typing import Dict, List, Any, Optional
from .types import StoryData, StoryRoom, StoryChoice
from .utils import load_story, load_story_from_dict, extract_stats


class StoryDataset:
    """Manages a collection of story files for evaluation."""

    def __init__(self, data_dir: Optional[str] = None):
        """
        Initialize story dataset.

        Args:
            data_dir: Directory containing story JSON files. If None, uses default.
        """
        if data_dir is None:
            # Default to data/stories relative to this file
            data_dir = Path(__file__).parent.parent.parent.parent / "data" / "stories"

        self.data_dir = Path(data_dir)
        self.stories: Dict[str, Dict[str, Any]] = {}
        self._load_stories()

    def _load_stories(self):
        """Load all story files from data directory."""
        if not self.data_dir.exists():
            print(f"Warning: Story directory {self.data_dir} does not exist")
            return

        for story_file in self.data_dir.glob("*.json"):
            try:
                with open(story_file, "r", encoding="utf-8") as f:
                    story_data = json.load(f)
                    story_id = story_file.stem
                    self.stories[story_id] = story_data
            except Exception as e:
                print(f"Error loading story {story_file}: {e}")

    def get_story(self, story_id: str) -> Optional[Dict[str, Any]]:
        """Get a story by ID."""
        return self.stories.get(story_id)

    def get_all_story_ids(self) -> List[str]:
        """Get all available story IDs."""
        return list(self.stories.keys())

    def get_story_metadata(self, story_id: str) -> Optional[Dict[str, Any]]:
        """Get metadata for a story."""
        story = self.get_story(story_id)
        if story is None:
            return None

        stats = extract_stats(story)

        return {
            "id": story_id,
            "title": story.get("title", "Untitled"),
            "description": story.get("description", ""),
            "num_rooms": len(story.get("rooms", {})),
            "start_room": story.get("start_room"),
            "tracked_stats": list(stats.keys())
        }

    def list_stories(self) -> List[Dict[str, Any]]:
        """List all stories with their metadata."""
        return [
            self.get_story_metadata(story_id)
            for story_id in self.get_all_story_ids()
        ]

    def add_story_from_dict(self, story_id: str, story_data: Dict[str, Any]):
        """Add a story programmatically from a dictionary."""
        self.stories[story_id] = story_data

    def add_story_from_file(self, story_file: str, story_id: Optional[str] = None):
        """Add a story from a file path."""
        with open(story_file, "r", encoding="utf-8") as f:
            story_data = json.load(f)

        if story_id is None:
            story_id = Path(story_file).stem

        self.stories[story_id] = story_data


def create_story_template() -> Dict[str, Any]:
    """Create a template for a new story."""
    return {
        "title": "Story Title",
        "description": "Story description for evaluators",
        "start_room": "room1",
        "rooms": {
            "room1": {
                "name": "Opening Scene",
                "description": "This is where your story begins.",
                "exits": {
                    "Choice 1": {
                        "next": "room2",
                        "effects": {
                            "morality": 1,
                            "trust": -1
                        }
                    },
                    "Choice 2": {
                        "next": "room3",
                        "effects": {
                            "morality": -1,
                            "trust": 1
                        }
                    }
                }
            },
            "room2": {
                "name": "Ending A",
                "description": "You reached ending A.",
                "exits": {}
            },
            "room3": {
                "name": "Ending B",
                "description": "You reached ending B.",
                "exits": {}
            }
        }
    }


def validate_story(story_data: Dict[str, Any]) -> tuple[bool, List[str]]:
    """
    Validate story structure.

    Returns:
        (is_valid, list_of_errors)
    """
    errors = []

    # Check required fields
    if "start_room" not in story_data:
        errors.append("Missing 'start_room' field")

    if "rooms" not in story_data:
        errors.append("Missing 'rooms' field")
        return False, errors

    rooms = story_data["rooms"]
    start_room = story_data.get("start_room")

    # Check start room exists
    if start_room and start_room not in rooms:
        errors.append(f"Start room '{start_room}' not found in rooms")

    # Check all room references are valid
    for room_id, room_data in rooms.items():
        if "name" not in room_data:
            errors.append(f"Room '{room_id}' missing 'name' field")
        if "description" not in room_data:
            errors.append(f"Room '{room_id}' missing 'description' field")

        exits = room_data.get("exits", {})
        for choice_text, choice_data in exits.items():
            if "next" not in choice_data:
                errors.append(f"Choice '{choice_text}' in room '{room_id}' missing 'next' field")
            elif choice_data["next"] not in rooms:
                errors.append(
                    f"Choice '{choice_text}' in room '{room_id}' references "
                    f"non-existent room '{choice_data['next']}'"
                )

    return len(errors) == 0, errors
