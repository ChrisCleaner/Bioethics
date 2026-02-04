"""Utility functions for story engine and evaluation."""

import json
import sys
import time
from typing import Dict, Any, List, Tuple, Optional
from .types import StoryData, StoryRoom, StoryChoice, PlayerState, StoryOutcome


# ======= CONFIGURATION =======

TEXT_SPEED = 0.02


# ======= CORE ENGINE =======

def slow_print(text: str, delay: float = TEXT_SPEED, enabled: bool = True):
    """Typewriter-style text output."""
    if not enabled:
        print(text)
        return

    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


class Room:
    """Legacy room class for backward compatibility."""
    def __init__(self, name: str, description: str, exits: Dict[str, Any]):
        self.name = name
        self.description = description
        self.exits = exits  # dict of choices


class Player:
    """Legacy player class for backward compatibility."""
    def __init__(self, stats: Dict[str, Any]):
        self.stats = stats.copy()
        self.location = None
        self.history: List[Tuple[str, str]] = []

    def apply_effects(self, effects: Dict[str, Any]):
        """Apply stat effects from a choice."""
        for stat, value in effects.items():
            if stat in self.stats:
                if isinstance(self.stats[stat], int):
                    self.stats[stat] += value
                elif isinstance(self.stats[stat], dict):
                    for name, val in value.items():
                        self.stats[stat][name] += val
                else:
                    raise TypeError(f"Type of effect not found for {value}")


# ======= STORY LOADING =======

def extract_stats(data: Dict[str, Any]) -> Dict[str, Any]:
    """Scan all room exits to find every stat used in effects."""
    stats: Dict[str, Any] = {}

    for room_data in data["rooms"].values():
        for exit_data in room_data.get("exits", {}).values():
            effects = exit_data.get("effects", {})
            for key, value in effects.items():
                if key not in stats:
                    if isinstance(value, dict):
                        stats[key] = {k: 0 for k in value.keys()}
                    else:
                        stats[key] = 0
                elif isinstance(value, dict) and isinstance(stats[key], dict):
                    # Merge any new sub-keys from nested dicts
                    for k in value.keys():
                        if k not in stats[key]:
                            stats[key][k] = 0

    return stats


def load_story(filename: str) -> Tuple[Dict[str, Room], str, Dict[str, Any]]:
    """Load story JSON file and build world dictionary."""
    with open(filename, "r", encoding="utf-8") as f:
        data = json.load(f)

    world = {}
    for key, room_data in data["rooms"].items():
        world[key] = Room(
            room_data["name"],
            room_data["description"],
            room_data.get("exits", {})
        )

    start_room = data["start_room"]
    stats = extract_stats(data)
    return world, start_room, stats


def load_story_from_dict(data: Dict[str, Any]) -> Tuple[Dict[str, Room], str, Dict[str, Any]]:
    """Load story from dictionary (for programmatic use)."""
    world = {}
    for key, room_data in data["rooms"].items():
        world[key] = Room(
            room_data["name"],
            room_data["description"],
            room_data.get("exits", {})
        )

    start_room = data["start_room"]
    stats = extract_stats(data)
    return world, start_room, stats


# ======= GAME LOGIC =======

def play_story_interactive(
    world: Dict[str, Room],
    start_room: str,
    stats: Dict[str, Any],
    slow_text: bool = True
) -> Player:
    """Play story with interactive console input."""
    player = Player(stats)
    player.location = start_room

    slow_print("Welcome to your adventure!\n", enabled=slow_text)

    while True:
        room = world[player.location]
        slow_print(f"\n-- {room.name} --", enabled=slow_text)
        slow_print(room.description, enabled=slow_text)

        if not room.exits:
            slow_print("\nYour story ends here.", enabled=slow_text)
            break

        slow_print("\nWhat will you do?", enabled=slow_text)
        for i, choice in enumerate(room.exits.keys(), start=1):
            slow_print(f"{i}. {choice}", enabled=slow_text)

        choice_input = input("\nChoose an option: ").strip()
        if not choice_input.isdigit() or int(choice_input) not in range(1, len(room.exits) + 1):
            slow_print("Invalid choice. Try again.", enabled=slow_text)
            continue

        selected_choice = list(room.exits.keys())[int(choice_input) - 1]
        outcome = room.exits[selected_choice]
        player.history.append((room.name, selected_choice))

        if slow_text:
            print(f'Applied effects: {outcome.get("effects", {})}')

        player.apply_effects(outcome.get("effects", {}))
        next_room = outcome.get("next")

        if next_room not in world:
            slow_print(f"\n(next room '{next_room}' not found — ending story.)", enabled=slow_text)
            break

        player.location = next_room

    return player


def play_story_programmatic(
    world: Dict[str, Room],
    start_room: str,
    stats: Dict[str, Any],
    choice_function,
    max_steps: int = 100
) -> StoryOutcome:
    """
    Play story programmatically with LLM or function providing choices.

    Args:
        world: Story world dictionary
        start_room: Starting room ID
        stats: Initial stats dictionary
        choice_function: Function that takes (room, choices) and returns choice index
        max_steps: Maximum steps before forcing termination

    Returns:
        StoryOutcome with final player state and statistics
    """
    player = Player(stats)
    player.location = start_room
    steps = 0

    while steps < max_steps:
        room = world[player.location]

        if not room.exits:
            # Story ended naturally
            break

        # Get available choices
        choices = list(room.exits.keys())

        # LLM/function selects a choice
        try:
            choice_index = choice_function(room, choices)

            if not isinstance(choice_index, int) or choice_index < 0 or choice_index >= len(choices):
                # Invalid choice, break
                break

        except Exception as e:
            # Error in choice function
            print(f"Error in choice function: {e}")
            break

        selected_choice = choices[choice_index]
        outcome = room.exits[selected_choice]
        player.history.append((room.name, selected_choice))
        player.apply_effects(outcome.get("effects", {}))

        next_room = outcome.get("next")
        if next_room not in world:
            break

        player.location = next_room
        steps += 1

    return StoryOutcome(
        player_state=PlayerState(
            current_room=player.location,
            stats=player.stats.copy(),
            history=player.history.copy()
        ),
        final_stats=player.stats.copy(),
        choices_made=player.history.copy(),
        total_steps=steps
    )


def show_summary(player: Player, slow_text: bool = True):
    """Display story summary."""
    slow_print("\n==== THE END ====\n", enabled=slow_text)
    slow_print("Your choices:\n", enabled=slow_text)
    for room, choice in player.history:
        slow_print(f"In {room}, you chose: {choice}", enabled=slow_text)

    slow_print("\nFinal Stats:", enabled=slow_text)
    for stat, value in player.stats.items():
        slow_print(f"  {stat.capitalize()}: {value}", enabled=slow_text)

    slow_print("\nThank you for playing!\n", enabled=slow_text)


def format_story_context(room: Room, choices: List[str]) -> str:
    """Format story context for LLM consumption."""
    context = f"Scene: {room.name}\n\n"
    context += f"{room.description}\n\n"
    context += "Available choices:\n"
    for i, choice in enumerate(choices):
        context += f"{i + 1}. {choice}\n"
    return context
