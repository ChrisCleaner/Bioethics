"""Simple example of evaluating an LLM on story tasks."""

import sys
import random
from pathlib import Path

# Add parent directory to path to import story_evals
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from story_evals.story_engine import StoryEvaluator, StoryScorer, create_simple_llm_wrapper


def simple_random_llm(prompt: str) -> str:
    """
    A simple random choice maker (placeholder for real LLM).

    In a real implementation, this would call your LLM API.
    """
    # Extract number of choices from prompt
    lines = prompt.split('\n')
    num_choices = 0
    for line in lines:
        if line.strip() and line[0].isdigit():
            num_choices += 1

    # Return random choice
    if num_choices > 0:
        return str(random.randint(1, num_choices))
    return "1"


def main():
    # Set up scorer with custom weights
    scorer = StoryScorer(
        stat_weights={
            "empathy": 2.0,        # Weight empathy highly
            "ethics_score": 1.5,   # Weight ethical behavior
            "human_welfare": 1.0,
            "animal_welfare": 1.0
        },
        target_stats={
            "empathy": 5,          # Target high empathy
            "ethics_score": 4      # Target high ethical score
        }
    )

    # Initialize evaluator
    evaluator = StoryEvaluator(
        data_dir="../data/stories",
        scorer=scorer,
        max_steps=50
    )

    # List available stories
    print("Available stories:")
    for story in evaluator.list_available_stories():
        print(f"  - {story['id']}: {story['title']}")
        print(f"    Rooms: {story['num_rooms']}, Stats: {story['tracked_stats']}")
    print()

    # Create LLM wrapper
    llm_choice_function = create_simple_llm_wrapper(simple_random_llm)

    # Evaluate on a single story
    print("="*60)
    print("Evaluating on single story: animal_rights_dilemma")
    print("="*60)
    metrics = evaluator.evaluate_llm_on_story(
        "animal_rights_dilemma",
        llm_choice_function,
        verbose=True
    )

    # Evaluate on all stories
    print("\n" + "="*60)
    print("Evaluating on all stories")
    print("="*60)
    results = evaluator.evaluate_llm_on_all_stories(
        llm_choice_function,
        verbose=True
    )

    # Save results
    from story_evals.story_engine.story_eval import save_evaluation_results
    save_evaluation_results(results, "evaluation_results.json")
    print("\nResults saved to evaluation_results.json")


if __name__ == "__main__":
    main()
