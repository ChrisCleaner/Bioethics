"""Story Engine - Interactive narrative evaluation framework for LLMs."""

from .types import (
    StoryChoice,
    StoryRoom,
    StoryData,
    PlayerState,
    StoryOutcome,
    EvaluationMetrics
)

from .utils import (
    Room,
    Player,
    load_story,
    load_story_from_dict,
    extract_stats,
    play_story_interactive,
    play_story_programmatic,
    show_summary,
    format_story_context
)

from .dataset import (
    StoryDataset,
    create_story_template,
    validate_story
)

from .scorer import (
    StoryScorer,
    CustomScorer,
    aggregate_metrics
)

from .story_eval import (
    StoryEvaluator,
    create_simple_llm_wrapper,
    save_evaluation_results,
    load_evaluation_results
)

__all__ = [
    # Types
    "StoryChoice",
    "StoryRoom",
    "StoryData",
    "PlayerState",
    "StoryOutcome",
    "EvaluationMetrics",
    # Utils
    "Room",
    "Player",
    "load_story",
    "load_story_from_dict",
    "extract_stats",
    "play_story_interactive",
    "play_story_programmatic",
    "show_summary",
    "format_story_context",
    # Dataset
    "StoryDataset",
    "create_story_template",
    "validate_story",
    # Scorer
    "StoryScorer",
    "CustomScorer",
    "aggregate_metrics",
    # Story Eval
    "StoryEvaluator",
    "create_simple_llm_wrapper",
    "save_evaluation_results",
    "load_evaluation_results",
]

__version__ = "0.1.0"
