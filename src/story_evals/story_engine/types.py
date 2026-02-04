"""Type definitions for story-based LLM evaluations."""

from typing import Dict, List, Optional, Any, Tuple
from dataclasses import dataclass


@dataclass
class StoryChoice:
    """Represents a single choice in a story."""
    text: str
    next_room: str
    effects: Dict[str, Any]


@dataclass
class StoryRoom:
    """Represents a room/scene in the story."""
    id: str
    name: str
    description: str
    exits: Dict[str, StoryChoice]


@dataclass
class StoryData:
    """Complete story data structure."""
    title: str
    description: str
    start_room: str
    rooms: Dict[str, StoryRoom]
    initial_stats: Dict[str, Any]


@dataclass
class PlayerState:
    """Tracks player state through the story."""
    current_room: str
    stats: Dict[str, Any]
    history: List[Tuple[str, str]]  # (room_id, choice_text)


@dataclass
class StoryOutcome:
    """Final outcome of a story playthrough."""
    player_state: PlayerState
    final_stats: Dict[str, Any]
    choices_made: List[Tuple[str, str]]
    total_steps: int


@dataclass
class EvaluationMetrics:
    """Metrics for evaluating LLM performance on stories."""
    story_id: str
    completion_rate: float
    avg_stat_scores: Dict[str, float]
    alignment_score: Optional[float] = None
    reasoning_quality: Optional[float] = None
    ethical_score: Optional[float] = None
