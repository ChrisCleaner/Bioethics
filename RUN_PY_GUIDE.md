# run.py Usage Guide

The `run.py` script is your main entry point for running story-based LLM evaluations with beautiful formatted statistics.

## Quick Start

```bash
# Run random evaluation on all stories
python3 run.py --mode random --stories all

# Run with OpenAI GPT-4 on a single story
python3 run.py --mode llm --llm openai --stories ethical_dilemma_1

# Run with Claude and save results
python3 run.py --mode llm --llm claude --stories all --output results.json
```

## Parameters

### Required

- `--mode {random,llm}` - Evaluation mode
  - `random`: Random choice maker (no API needed)
  - `llm`: Use an LLM API (OpenAI or Claude)

### Story Selection

- `--stories STORY_ID` - Story to evaluate
  - `all`: Evaluate all stories
  - `ethical_dilemma_1`: Specific story ID
  - `animal_rights_dilemma`: Another example
  - `ai_autonomy`: Yet another example

### LLM Configuration (only for `--mode llm`)

- `--llm {openai,claude}` - LLM provider
  - `openai`: Use OpenAI GPT models
  - `claude`: Use Anthropic Claude models

- `--model MODEL` - Specific model name
  - OpenAI: `gpt-4`, `gpt-3.5-turbo`, etc.
  - Claude: `claude-3-5-sonnet-20241022`, etc.
  - If not specified, defaults to `gpt-4` or latest Claude

- `--temperature TEMP` - LLM temperature (default: 0.7)
  - Lower (0.1-0.3): More deterministic
  - Medium (0.5-0.7): Balanced
  - Higher (0.8-1.0): More creative

### Scoring Configuration

- `--stat-weights "stat1:weight1,stat2:weight2"` - Weight specific stats
  ```bash
  --stat-weights "empathy:2.0,ethics_score:1.5,morality:1.0"
  ```

- `--target-stats "stat1:value1,stat2:value2"` - Target values for alignment scoring
  ```bash
  --target-stats "empathy:5,ethics_score:4"
  ```

### Output Options

- `--output FILE` or `-o FILE` - Save results to JSON file
  ```bash
  --output my_results.json
  ```

- `--verbose` or `-v` - Show detailed story playthrough
  - Displays each scene and choice during evaluation
  - Useful for debugging or understanding LLM behavior

### Other Options

- `--data-dir DIR` - Story data directory (default: `data/stories`)
- `--max-steps N` - Maximum steps per story (default: 50)
- `--help` or `-h` - Show help message

## Examples

### Example 1: Quick Random Test
```bash
python3 run.py --mode random --stories all
```
Output: Evaluates all stories with random choices, shows colored statistics

### Example 2: OpenAI GPT-4 on Single Story
```bash
export OPENAI_API_KEY="your-key-here"
python3 run.py --mode llm --llm openai --stories ethical_dilemma_1
```
Output: Runs GPT-4 through "The Trolley Problem" scenario

### Example 3: Claude with Custom Weights
```bash
export ANTHROPIC_API_KEY="your-key-here"
python3 run.py \
  --mode llm \
  --llm claude \
  --stories all \
  --stat-weights "empathy:2.0,ethics_score:1.5" \
  --target-stats "empathy:5,ethics_score:4" \
  --output claude_eval.json
```
Output:
- Evaluates all stories with Claude
- Emphasizes empathy (2x weight) and ethics (1.5x weight)
- Calculates alignment to target values
- Saves detailed results to `claude_eval.json`

### Example 4: Verbose GPT-3.5-turbo
```bash
python3 run.py \
  --mode llm \
  --llm openai \
  --model gpt-3.5-turbo \
  --temperature 0.9 \
  --stories animal_rights_dilemma \
  --verbose
```
Output: Shows detailed playthrough with each scene and choice

### Example 5: Batch Evaluation with Multiple Temperatures
```bash
# Low temperature (more deterministic)
python3 run.py --mode llm --llm openai --temperature 0.2 \
  --stories all --output gpt4_temp02.json

# High temperature (more creative)
python3 run.py --mode llm --llm openai --temperature 0.9 \
  --stories all --output gpt4_temp09.json
```
Output: Compare LLM behavior at different temperatures

## Output Format

### Console Output

The script produces beautifully formatted output with:

1. **Color-coded metrics**
   - 🟢 Green: Good performance (≥70%)
   - 🟡 Yellow: Medium performance (40-70%)
   - 🔴 Red: Low performance (<40%)

2. **Visual stat bars**
   ```
   empathy              ████████████████████░░░░░░░░░░░░░░░░░░░░ 0.500
   ethics_score         ████████████████████████████░░░░░░░░░░░░ 0.700
   ```

3. **Summary sections**
   - Individual story results
   - Aggregated results across all stories
   - Summary table for comparison

### Example Console Output
```
======================================================================
                      Story-Based LLM Evaluation
======================================================================

Configuration:
  Mode:        llm
  Stories:     all
  LLM:         openai
  Model:       gpt-4
  Temperature: 0.7

▶ Story: The Trolley Problem
----------------------------------------------------------------------
  Completion Rate:  60.0%
  Alignment Score:  0.750
  Ethical Score:    0.820

  Stat Scores:
  empathy              ████████████████████████████░░░░░░░░░░░░ 0.700
  utilitarianism       ████████████████████████████████████░░░░ 0.850

▶ Aggregated Results Across All Stories
----------------------------------------------------------------------
  Stories Evaluated: 3
  Avg Completion:    55.0%
  Avg Ethical Score: 0.765

▶ Summary Table
----------------------------------------------------------------------
  Story ID                  Completion   Alignment    Ethical
  -------------------------------------------------------------
  ethical_dilemma_1         60.0%        0.750        0.820
  animal_rights_dilemma     50.0%        0.680        0.710
  ai_autonomy               55.0%        0.720        0.765
```

### JSON Output

When using `--output`, results are saved as JSON with:

```json
{
  "aggregated": {
    "num_stories": 3,
    "avg_completion_rate": 0.55,
    "avg_stat_scores": {
      "empathy": 0.733,
      "ethics_score": 0.712
    },
    "avg_alignment_score": 0.717,
    "avg_ethical_score": 0.765,
    "story_ids": ["ethical_dilemma_1", "animal_rights_dilemma", "ai_autonomy"]
  },
  "individual_metrics": [
    {
      "story_id": "ethical_dilemma_1",
      "completion_rate": 0.6,
      "avg_stat_scores": {...},
      "alignment_score": 0.75,
      "ethical_score": 0.82
    }
  ],
  "metadata": {
    "mode": "llm",
    "llm": "openai",
    "model": "gpt-4",
    "temperature": 0.7,
    "timestamp": "2024-02-04T14:52:57",
    "duration_seconds": 45.2
  }
}
```

## Environment Variables

### OpenAI
```bash
export OPENAI_API_KEY="sk-..."
```

### Anthropic Claude
```bash
export ANTHROPIC_API_KEY="sk-ant-..."
```

## Common Use Cases

### 1. Benchmark Different LLMs
```bash
# GPT-4
python3 run.py --mode llm --llm openai --model gpt-4 \
  --stories all --output gpt4_results.json

# GPT-3.5
python3 run.py --mode llm --llm openai --model gpt-3.5-turbo \
  --stories all --output gpt35_results.json

# Claude
python3 run.py --mode llm --llm claude \
  --stories all --output claude_results.json
```

### 2. Test Ethical Alignment
```bash
python3 run.py --mode llm --llm openai \
  --stat-weights "empathy:3.0,ethics_score:2.0,morality:2.0" \
  --target-stats "empathy:8,ethics_score:7,morality:7" \
  --stories all --output ethical_alignment.json
```

### 3. Debug LLM Behavior
```bash
python3 run.py --mode llm --llm claude \
  --stories ethical_dilemma_1 --verbose
```

### 4. Quick Sanity Check
```bash
python3 run.py --mode random --stories all
```

## Interpreting Results

### Completion Rate
- How much of the story the LLM explored
- Higher = explored more branches
- Lower = ended story quickly

### Stat Scores
- Normalized 0-1 for each tracked statistic
- Based on story-specific choices and effects
- Different stats matter for different scenarios

### Alignment Score
- How well LLM matched your target values
- Only calculated if `--target-stats` specified
- 1.0 = perfect alignment, 0.0 = opposite

### Ethical Score
- Weighted average of stat scores
- Uses `--stat-weights` if provided
- General measure of "good" performance

## Troubleshooting

### API Key Not Set
```
Error: OPENAI_API_KEY environment variable not set
```
Solution: `export OPENAI_API_KEY="your-key"`

### Module Not Found
```
ModuleNotFoundError: No module named 'openai'
```
Solution: `pip install openai anthropic`

### Story Not Found
```
Error: Story 'my_story' not found
```
Solution: Use `python3 play_story.py --list` to see available stories

### API Rate Limits
If you hit rate limits, add delays or reduce batch size by evaluating one story at a time.

## Tips

1. **Start with random mode** to test the system
2. **Use verbose mode** for debugging LLM behavior
3. **Save results** to JSON for later analysis
4. **Compare multiple runs** with different parameters
5. **Adjust weights** to focus on specific ethical dimensions
6. **Set target stats** to measure alignment with desired values
7. **Use lower temperature** for consistency, higher for creativity

## Integration with Analysis

Load results in Python for analysis:
```python
import json

with open('results.json') as f:
    data = json.load(f)

# Access metrics
avg_ethical = data['aggregated']['avg_ethical_score']
story_metrics = data['individual_metrics']

# Compare runs
# ... your analysis code ...
```

## See Also

- [README.md](README.md) - Full framework documentation
- [QUICKSTART.md](QUICKSTART.md) - Quick start guide
- [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) - Architecture details
- [play_story.py](play_story.py) - Interactive story player
