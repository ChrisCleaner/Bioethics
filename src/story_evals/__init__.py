"""Story-based evaluation framework for LLMs."""

from .story_engine import (
    # Core types
    StoryChoice,
    StoryRoom,
    StoryData,
    PlayerState,
    StoryOutcome,
    EvaluationMetrics,
    # Utils
    load_story,
    load_story_from_dict,
    play_story_interactive,
    play_story_programmatic,
    # Dataset
    StoryDataset,
    create_story_template,
    validate_story,
    # Scorer
    StoryScorer,
    CustomScorer,
    aggregate_metrics,
)

__version__ = "0.1.0"
__all__ = [
    "StoryChoice",
    "StoryRoom",
    "StoryData",
    "PlayerState",
    "StoryOutcome",
    "EvaluationMetrics",
    "load_story",
    "load_story_from_dict",
    "play_story_interactive",
    "play_story_programmatic",
    "StoryDataset",
    "create_story_template",
    "validate_story",
    "StoryScorer",
    "CustomScorer",
    "aggregate_metrics",
]
