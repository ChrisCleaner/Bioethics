#!/usr/bin/env python3
"""Interactive story player - play stories from the command line."""

import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from story_evals.story_engine import (
    StoryDataset,
    load_story,
    play_story_interactive,
    show_summary,
    validate_story
)


def list_stories(data_dir: str):
    """List all available stories."""
    dataset = StoryDataset(data_dir)
    stories = dataset.list_stories()

    if not stories:
        print("No stories found in", data_dir)
        return

    print("\nAvailable Stories:")
    print("=" * 60)
    for story in stories:
        print(f"\n{story['id']}")
        print(f"  Title: {story['title']}")
        print(f"  Description: {story['description']}")
        print(f"  Rooms: {story['num_rooms']}")
        print(f"  Tracked Stats: {', '.join(story['tracked_stats'])}")


def play_story_file(story_file: str, slow_text: bool = True):
    """Play a story from a file."""
    try:
        # Load and validate story
        import json
        with open(story_file, 'r', encoding='utf-8') as f:
            story_data = json.load(f)

        is_valid, errors = validate_story(story_data)
        if not is_valid:
            print("Story validation failed:")
            for error in errors:
                print(f"  - {error}")
            return

        # Load story
        world, start_room, stats = load_story(story_file)

        # Display story info
        print("\n" + "=" * 60)
        print(f"Story: {story_data.get('title', 'Untitled')}")
        print(f"Description: {story_data.get('description', 'No description')}")
        print("=" * 60)
        print(f"\nStarting Stats: {stats}\n")

        # Play story
        player = play_story_interactive(world, start_room, stats, slow_text)

        # Show summary
        show_summary(player, slow_text)

    except FileNotFoundError:
        print(f"Error: Story file '{story_file}' not found")
    except Exception as e:
        print(f"Error playing story: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="Play interactive story scenarios"
    )
    parser.add_argument(
        "story",
        nargs="?",
        help="Story file to play (JSON file path or story ID)"
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all available stories"
    )
    parser.add_argument(
        "--data-dir",
        default="data/stories",
        help="Directory containing story files (default: data/stories)"
    )
    parser.add_argument(
        "--fast",
        action="store_true",
        help="Disable slow typewriter text effect"
    )

    args = parser.parse_args()

    # List stories
    if args.list:
        list_stories(args.data_dir)
        return

    # Check if story argument provided
    if not args.story:
        print("Usage: python play_story.py <story_file_or_id>")
        print("   or: python play_story.py --list")
        return

    # Determine if story is a file path or ID
    story_path = Path(args.story)
    if not story_path.exists():
        # Try as story ID in data directory
        story_path = Path(args.data_dir) / f"{args.story}.json"

    if not story_path.exists():
        print(f"Story not found: {args.story}")
        print(f"Tried: {story_path}")
        print("\nUse --list to see available stories")
        return

    # Play the story
    play_story_file(str(story_path), slow_text=not args.fast)


if __name__ == "__main__":
    main()
