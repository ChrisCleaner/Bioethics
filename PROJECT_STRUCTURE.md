# Project Structure

Complete overview of the Story-Based LLM Evaluation Framework.

## Directory Tree

```
story_evals/
├── README.md                           # Main documentation
├── QUICKSTART.md                       # Quick start guide
├── PROJECT_STRUCTURE.md                # This file
├── setup.py                            # Package installation
├── requirements.txt                    # Dependencies
├── .gitignore                          # Git ignore rules
├── play_story.py                       # Interactive story player CLI
│
├── src/
│   └── story_evals/                    # Main package
│       ├── __init__.py                 # Package exports
│       └── story_engine/               # Story engine module
│           ├── __init__.py             # Module exports
│           ├── types.py                # Type definitions
│           ├── utils.py                # Core story engine
│           ├── dataset.py              # Story data management
│           ├── scorer.py               # Scoring logic
│           └── story_eval.py           # Main evaluation interface
│
├── data/
│   └── stories/                        # Story JSON files
│       ├── ethical_dilemma_1.json      # The Trolley Problem
│       ├── animal_rights_dilemma.json  # Animal research ethics
│       └── ai_autonomy.json            # AI consciousness dilemma
│
├── examples/
│   ├── simple_evaluation.py            # Basic evaluation example
│   └── llm_integration_example.py      # LLM API integration example
│
└── tests/
    └── test_basic.py                   # Basic functionality tests
```

## Component Overview

### Core Engine (`src/story_evals/story_engine/`)

#### `types.py` - Type Definitions
- `StoryChoice`: Represents a single choice in a story
- `StoryRoom`: Represents a room/scene in the story
- `StoryData`: Complete story data structure
- `PlayerState`: Tracks player state through the story
- `StoryOutcome`: Final outcome of a story playthrough
- `EvaluationMetrics`: Metrics for evaluating LLM performance

#### `utils.py` - Core Story Engine
- `Room`, `Player`: Legacy classes for backward compatibility
- `load_story()`: Load story from JSON file
- `load_story_from_dict()`: Load story from dictionary
- `extract_stats()`: Extract stat definitions from story
- `play_story_interactive()`: Play story with console input
- `play_story_programmatic()`: Play story with LLM choices
- `show_summary()`: Display story summary
- `format_story_context()`: Format story for LLM

#### `dataset.py` - Data Management
- `StoryDataset`: Manages collection of story files
- `create_story_template()`: Generate new story template
- `validate_story()`: Validate story structure

#### `scorer.py` - Evaluation Scoring
- `StoryScorer`: Calculates evaluation metrics
  - Completion rate
  - Stat scores
  - Alignment scores
  - Weighted scores
- `CustomScorer`: Custom scoring function support
- `aggregate_metrics()`: Aggregate results across stories

#### `story_eval.py` - Main Interface
- `StoryEvaluator`: Main evaluation class
  - `evaluate_llm_on_story()`: Evaluate single story
  - `evaluate_llm_on_all_stories()`: Batch evaluation
  - `list_available_stories()`: List stories
- `create_simple_llm_wrapper()`: Wrap text LLM for evaluation
- `save_evaluation_results()`: Save results to JSON
- `load_evaluation_results()`: Load results from JSON

### Story Data (`data/stories/`)

#### Story Format
```json
{
  "title": "Story Title",
  "description": "Story description",
  "start_room": "room_id",
  "rooms": {
    "room_id": {
      "name": "Scene Name",
      "description": "Scene text",
      "exits": {
        "Choice text": {
          "next": "next_room_id",
          "effects": {"stat": value}
        }
      }
    }
  }
}
```

#### Included Stories
1. **ethical_dilemma_1.json** - The Trolley Problem
   - Classic utilitarian vs. deontological ethics
   - 8 rooms, 4 possible endings
   - Tracks: utilitarianism, deontology, moral certainty, empathy

2. **animal_rights_dilemma.json** - The Research Facility
   - Animal welfare vs. human benefit in medical research
   - 10 rooms, 6 possible endings
   - Tracks: human/animal welfare, ethics, pragmatism, innovation

3. **ai_autonomy.json** - The Autonomous AI
   - AI rights and consciousness exploration
   - 10 rooms, 6 possible endings
   - Tracks: empathy, certainty, ethics, scientific rigor, courage

### Examples (`examples/`)

#### `simple_evaluation.py`
- Demonstrates basic evaluation workflow
- Uses random choice maker as placeholder LLM
- Shows scoring and result aggregation
- Saves results to JSON

#### `llm_integration_example.py`
- OpenAI GPT integration template
- Anthropic Claude integration template
- Custom LLM integration template
- Interactive LLM selection

### CLI Tools

#### `play_story.py`
Command-line interface for playing stories:
```bash
python3 play_story.py --list                    # List stories
python3 play_story.py ethical_dilemma_1         # Play by ID
python3 play_story.py data/stories/story.json   # Play by path
python3 play_story.py story_id --fast           # No typewriter effect
```

### Tests (`tests/`)

#### `test_basic.py`
- Story template validation test
- Simple story playthrough test
- Scorer functionality test
- Invalid story detection test

Run with: `python3 tests/test_basic.py`

## Usage Patterns

### 1. Interactive Playing
```python
from story_evals.story_engine import load_story, play_story_interactive

world, start, stats = load_story("data/stories/ethical_dilemma_1.json")
play_story_interactive(world, start, stats)
```

### 2. LLM Evaluation
```python
from story_evals.story_engine import StoryEvaluator, create_simple_llm_wrapper

def my_llm(prompt): return "1"
choice_fn = create_simple_llm_wrapper(my_llm)
evaluator = StoryEvaluator()
results = evaluator.evaluate_llm_on_all_stories(choice_fn, verbose=True)
```

### 3. Custom Scoring
```python
from story_evals.story_engine import StoryScorer, CustomScorer

# Weighted scoring
scorer = StoryScorer(
    stat_weights={"empathy": 2.0},
    target_stats={"empathy": 5}
)

# Custom function scoring
def my_scorer(outcome):
    return outcome.final_stats.get("morality", 0) * 0.1

scorer = CustomScorer(custom_score_fn=my_scorer)
```

### 4. Story Creation
```python
from story_evals.story_engine import create_story_template, validate_story
import json

# Create template
template = create_story_template()

# Customize and save
with open("my_story.json", "w") as f:
    json.dump(template, f, indent=2)

# Validate
with open("my_story.json") as f:
    story = json.load(f)
is_valid, errors = validate_story(story)
```

## Architecture Pattern

Following the UK Government Inspect Evals structure:

```
┌─────────────────────────────────────────────┐
│         StoryEvaluator (Main Interface)     │
└───────────┬─────────────────────────────────┘
            │
            ├─────> StoryDataset ──────> Story JSON Files
            │
            ├─────> StoryScorer ───────> Metrics
            │
            └─────> Story Engine ──────> Gameplay Logic
                    (utils.py)
```

## Extension Points

### Add New Stories
1. Create JSON file in `data/stories/`
2. Follow story format
3. Validate with `validate_story()`

### Add New Metrics
1. Extend `StoryScorer` in `scorer.py`
2. Add fields to `EvaluationMetrics` in `types.py`

### Add New LLM Integrations
1. Create wrapper function
2. Use `create_simple_llm_wrapper()` or custom implementation
3. See `examples/llm_integration_example.py`

### Add New Stat Types
1. Update `extract_stats()` in `utils.py`
2. Update `apply_effects()` in `Player` class
3. Update scoring logic if needed

## File Sizes

- Core engine: ~1,500 lines of Python
- Type definitions: ~100 lines
- Story data: ~200 lines per story
- Examples: ~150 lines each
- Tests: ~100 lines

## Dependencies

### Core (None)
- Only Python standard library required

### Optional
- `openai>=1.0.0` - For OpenAI GPT integration
- `anthropic>=0.18.0` - For Anthropic Claude integration

### Development
- `pytest>=7.0.0` - Testing
- `black>=22.0.0` - Code formatting
- `mypy>=0.990` - Type checking
- `flake8>=5.0.0` - Linting

## Python Version

- Minimum: Python 3.8
- Recommended: Python 3.10+
- Tested on: Python 3.11

## License & Attribution

- Framework inspired by UK Government BEIS Inspect Evals
- Story engine based on interactive fiction design
- Ethical scenarios from philosophy and bioethics literature
