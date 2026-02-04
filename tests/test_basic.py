"""Basic tests for story evaluation framework."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from story_evals.story_engine import (
    load_story_from_dict,
    play_story_programmatic,
    StoryScorer,
    validate_story,
    create_story_template
)


def test_story_template():
    """Test that story template is valid."""
    template = create_story_template()
    is_valid, errors = validate_story(template)
    assert is_valid, f"Template validation failed: {errors}"


def test_simple_story():
    """Test loading and playing a simple story."""
    story_data = {
        "title": "Test Story",
        "description": "A test",
        "start_room": "start",
        "rooms": {
            "start": {
                "name": "Start",
                "description": "Beginning",
                "exits": {
                    "Go to end": {
                        "next": "end",
                        "effects": {"score": 1}
                    }
                }
            },
            "end": {
                "name": "End",
                "description": "The end",
                "exits": {}
            }
        }
    }

    # Validate
    is_valid, errors = validate_story(story_data)
    assert is_valid, f"Story validation failed: {errors}"

    # Load
    world, start_room, stats = load_story_from_dict(story_data)
    assert start_room == "start"
    assert "score" in stats

    # Play with simple choice function
    def choice_fn(room, choices):
        return 0  # Always choose first option

    outcome = play_story_programmatic(world, start_room, stats, choice_fn, max_steps=10)

    # Verify outcome
    assert outcome.total_steps == 1
    assert outcome.final_stats["score"] == 1
    assert len(outcome.choices_made) == 1


def test_scorer():
    """Test basic scoring functionality."""
    from story_evals.story_engine.types import StoryOutcome, PlayerState

    # Create mock outcome
    outcome = StoryOutcome(
        player_state=PlayerState(
            current_room="end",
            stats={"morality": 5, "trust": 3},
            history=[("start", "Good choice")]
        ),
        final_stats={"morality": 5, "trust": 3},
        choices_made=[("start", "Good choice")],
        total_steps=1
    )

    # Test scoring
    scorer = StoryScorer()
    metrics = scorer.score_outcome(outcome, "test_story", max_steps=10)

    assert metrics.story_id == "test_story"
    assert metrics.completion_rate == 0.1  # 1 step out of 10
    assert "morality" in metrics.avg_stat_scores
    assert "trust" in metrics.avg_stat_scores


def test_invalid_story():
    """Test that invalid stories are detected."""
    invalid_story = {
        "start_room": "nonexistent",
        "rooms": {
            "start": {
                "name": "Start",
                "description": "Beginning",
                "exits": {}
            }
        }
    }

    is_valid, errors = validate_story(invalid_story)
    assert not is_valid
    assert len(errors) > 0


if __name__ == "__main__":
    # Run tests
    test_story_template()
    print("✓ Story template test passed")

    test_simple_story()
    print("✓ Simple story test passed")

    test_scorer()
    print("✓ Scorer test passed")

    test_invalid_story()
    print("✓ Invalid story test passed")

    print("\n✅ All tests passed!")
