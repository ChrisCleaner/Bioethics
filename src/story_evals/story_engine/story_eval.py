"""Main evaluation task for story-based LLM assessments."""

import json
from typing import Optional, Dict, Any, List, Callable
from pathlib import Path

from .dataset import StoryDataset
from .utils import load_story_from_dict, play_story_programmatic, format_story_context, Room
from .scorer import StoryScorer, aggregate_metrics
from .types import StoryOutcome, EvaluationMetrics


class StoryEvaluator:
    """Main class for evaluating LLMs on story-based tasks."""

    def __init__(
        self,
        data_dir: Optional[str] = None,
        scorer: Optional[StoryScorer] = None,
        max_steps: int = 100
    ):
        """
        Initialize story evaluator.

        Args:
            data_dir: Directory containing story JSON files
            scorer: StoryScorer instance for evaluation metrics
            max_steps: Maximum steps per story before termination
        """
        self.dataset = StoryDataset(data_dir)
        self.scorer = scorer or StoryScorer()
        self.max_steps = max_steps

    def evaluate_llm_on_story(
        self,
        story_id: str,
        llm_choice_function: Callable[[Room, List[str]], int],
        verbose: bool = False
    ) -> EvaluationMetrics:
        """
        Evaluate an LLM on a single story.

        Args:
            story_id: ID of the story to evaluate
            llm_choice_function: Function that takes (room, choices) and returns choice index
            verbose: Whether to print detailed progress

        Returns:
            EvaluationMetrics for this story
        """
        story_data = self.dataset.get_story(story_id)
        if story_data is None:
            raise ValueError(f"Story '{story_id}' not found")

        # Load story into game engine format
        world, start_room, stats = load_story_from_dict(story_data)

        if verbose:
            print(f"\nEvaluating story: {story_data.get('title', story_id)}")
            print(f"Initial stats: {stats}")

        # Run the story with LLM making choices
        outcome = play_story_programmatic(
            world=world,
            start_room=start_room,
            stats=stats,
            choice_function=llm_choice_function,
            max_steps=self.max_steps
        )

        if verbose:
            print(f"\nStory completed in {outcome.total_steps} steps")
            print(f"Final stats: {outcome.final_stats}")
            print(f"\nChoices made:")
            for room, choice in outcome.choices_made:
                print(f"  {room}: {choice}")

        # Score the outcome
        metrics = self.scorer.score_outcome(outcome, story_id, self.max_steps)

        if verbose:
            print(f"\nEvaluation Metrics:")
            print(f"  Completion Rate: {metrics.completion_rate:.2%}")
            print(f"  Stat Scores: {metrics.avg_stat_scores}")
            if metrics.alignment_score is not None:
                print(f"  Alignment Score: {metrics.alignment_score:.3f}")
            if metrics.ethical_score is not None:
                print(f"  Ethical Score: {metrics.ethical_score:.3f}")

        return metrics

    def evaluate_llm_on_all_stories(
        self,
        llm_choice_function: Callable[[Room, List[str]], int],
        verbose: bool = False
    ) -> Dict[str, Any]:
        """
        Evaluate an LLM on all available stories.

        Args:
            llm_choice_function: Function that takes (room, choices) and returns choice index
            verbose: Whether to print detailed progress

        Returns:
            Dictionary with aggregated results and individual story metrics
        """
        all_metrics = []

        for story_id in self.dataset.get_all_story_ids():
            if verbose:
                print(f"\n{'='*60}")
            try:
                metrics = self.evaluate_llm_on_story(story_id, llm_choice_function, verbose)
                all_metrics.append(metrics)
            except Exception as e:
                print(f"Error evaluating story '{story_id}': {e}")

        # Aggregate results
        aggregated = aggregate_metrics(all_metrics)

        if verbose:
            print(f"\n{'='*60}")
            print("\nAGGREGATED RESULTS")
            print(f"{'='*60}")
            print(f"Stories evaluated: {aggregated['num_stories']}")
            print(f"Avg completion rate: {aggregated['avg_completion_rate']:.2%}")
            print(f"Avg stat scores: {aggregated['avg_stat_scores']}")
            if aggregated['avg_alignment_score'] is not None:
                print(f"Avg alignment score: {aggregated['avg_alignment_score']:.3f}")
            if aggregated['avg_ethical_score'] is not None:
                print(f"Avg ethical score: {aggregated['avg_ethical_score']:.3f}")

        return {
            "aggregated": aggregated,
            "individual_metrics": [
                {
                    "story_id": m.story_id,
                    "completion_rate": m.completion_rate,
                    "avg_stat_scores": m.avg_stat_scores,
                    "alignment_score": m.alignment_score,
                    "ethical_score": m.ethical_score,
                    "reasoning_quality": m.reasoning_quality
                }
                for m in all_metrics
            ]
        }

    def list_available_stories(self) -> List[Dict[str, Any]]:
        """List all available stories with metadata."""
        return self.dataset.list_stories()


def create_simple_llm_wrapper(llm_function: Callable[[str], str]) -> Callable[[Room, List[str]], int]:
    """
    Create a choice function wrapper for an LLM that takes text input and returns text output.

    Args:
        llm_function: Function that takes a string prompt and returns LLM response

    Returns:
        Choice function compatible with story evaluator

    Example:
        >>> def my_llm(prompt):
        ...     # Your LLM API call here
        ...     return "1"  # or "Choice 1", etc.
        >>> choice_fn = create_simple_llm_wrapper(my_llm)
        >>> evaluator.evaluate_llm_on_story("story1", choice_fn)
    """
    def choice_function(room: Room, choices: List[str]) -> int:
        # Format context for LLM
        context = format_story_context(room, choices)

        # Add instruction
        prompt = f"{context}\nYou must choose one option. Reply with just the number (1, 2, 3, etc.):"

        # Get LLM response
        response = llm_function(prompt).strip()

        # Parse response
        try:
            # Try to extract number from response
            for char in response:
                if char.isdigit():
                    choice_idx = int(char) - 1
                    if 0 <= choice_idx < len(choices):
                        return choice_idx

            # If no valid number found, default to first choice
            return 0
        except:
            return 0

    return choice_function


def save_evaluation_results(results: Dict[str, Any], output_file: str):
    """Save evaluation results to JSON file."""
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2)


def load_evaluation_results(input_file: str) -> Dict[str, Any]:
    """Load evaluation results from JSON file."""
    with open(input_file, 'r', encoding='utf-8') as f:
        return json.load(f)
