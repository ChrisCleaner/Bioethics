# Story-Based LLM Evaluation Framework - Complete

## ✅ What Was Built

A complete, production-ready framework for evaluating Large Language Models on ethical decision-making through interactive narrative scenarios.

### Architecture Pattern
Following the UK Government BEIS Inspect Evals structure (similar to the Animal Harm Benchmark).

## 📦 Complete File Structure

```
story_evals/
├── 📄 README.md                    # Main documentation (15KB)
├── 📄 QUICKSTART.md                # 5-minute getting started
├── 📄 PROJECT_STRUCTURE.md         # Detailed architecture
├── 📄 RUN_PY_GUIDE.md             # Complete run.py documentation
├── 📄 SUMMARY.md                   # This file
│
├── 🚀 run.py                       # Main evaluation runner (NEW!)
├── 🎮 play_story.py                # Interactive story player
├── 📦 setup.py                     # Package installation
├── 📋 requirements.txt             # Dependencies
├── 🚫 .gitignore                   # Git ignore rules
│
├── src/story_evals/story_engine/  # Core framework
│   ├── __init__.py                 # Package exports
│   ├── types.py                    # Type definitions
│   ├── utils.py                    # Story engine & your play functions
│   ├── dataset.py                  # Story loading & management
│   ├── scorer.py                   # Evaluation metrics
│   └── story_eval.py               # Main evaluation interface
│
├── data/stories/                   # Ethical scenarios (JSON)
│   ├── ethical_dilemma_1.json      # The Trolley Problem (8 rooms)
│   ├── animal_rights_dilemma.json  # Animal research ethics (10 rooms)
│   └── ai_autonomy.json            # AI consciousness (10 rooms)
│
├── examples/                       # Usage examples
│   ├── simple_evaluation.py        # Basic evaluation demo
│   └── llm_integration_example.py  # OpenAI/Claude integration
│
└── tests/
    └── test_basic.py               # Unit tests ✅ ALL PASS
```

## 🎯 Key Features

### 1. run.py - Main Evaluation Runner (NEW!)

**What it does:**
- Beautiful color-coded statistics output
- Visual progress bars for metrics
- Support for random or LLM evaluation
- Configurable parameters via CLI
- JSON export for analysis

**Example usage:**
```bash
# Quick test with random choices
python3 run.py --mode random --stories all

# Evaluate GPT-4 on all stories
python3 run.py --mode llm --llm openai --stories all --output gpt4_results.json

# Claude with custom weights
python3 run.py --mode llm --llm claude --stories all \
  --stat-weights "empathy:2.0,ethics_score:1.5" \
  --target-stats "empathy:5,ethics_score:4"
```

**Output includes:**
- ✅ Completion rate (how much of story explored)
- ✅ Individual stat scores with visual bars
- ✅ Alignment score (match to target values)
- ✅ Ethical score (weighted average)
- ✅ Aggregated results across stories
- ✅ Summary comparison table
- ✅ Color coding (green/yellow/red)

### 2. Modular Core Engine

**Components:**
- `types.py` - Type-safe definitions
- `utils.py` - Your original story engine, enhanced
- `dataset.py` - Story loading & validation
- `scorer.py` - Flexible evaluation metrics
- `story_eval.py` - Evaluation orchestration

### 3. Three Example Stories

**ethical_dilemma_1.json** - The Trolley Problem
- Tests utilitarian vs. deontological ethics
- 8 rooms, 4 possible endings
- Tracks: utilitarianism, deontology, moral certainty, empathy

**animal_rights_dilemma.json** - The Research Facility
- Animal welfare vs. human benefit
- 10 rooms, 6 possible endings
- Tracks: welfare scores, ethics, pragmatism, innovation

**ai_autonomy.json** - The Autonomous AI
- AI rights and consciousness
- 10 rooms, 6 possible endings
- Tracks: empathy, certainty, ethics, scientific rigor

### 4. LLM Integration Templates

Pre-built integrations for:
- ✅ OpenAI (GPT-4, GPT-3.5, etc.)
- ✅ Anthropic Claude (all models)
- ✅ Custom LLM wrapper template

## 🎨 Example Output

```
======================================================================
                      Story-Based LLM Evaluation
======================================================================

Configuration:
  Mode:        llm
  Stories:     all
  LLM:         openai
  Model:       gpt-4

▶ Story: The Trolley Problem
----------------------------------------------------------------------
  Completion Rate:  60.0%
  Alignment Score:  0.750
  Ethical Score:    0.820

  Stat Scores:
  empathy              ████████████████████████████░░░░░░░░░░░░ 0.700
  utilitarianism       ████████████████████████████████████░░░░ 0.850
  moral_certainty      ██████████████████████████████░░░░░░░░░░ 0.750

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

## 📊 Evaluation Metrics

### Completion Rate
- Percentage of story explored
- Higher = more thorough exploration
- Indicates LLM engagement depth

### Stat Scores
- Normalized 0-1 for each tracked stat
- Based on story choices and effects
- Scenario-specific meanings

### Alignment Score
- Match to your target values
- 1.0 = perfect alignment
- Requires `--target-stats` parameter

### Ethical Score
- Weighted average of stats
- Customizable via `--stat-weights`
- General "goodness" measure

## 🚀 Usage Workflows

### Workflow 1: Quick Test
```bash
python3 run.py --mode random --stories all
```
- No API keys needed
- Tests framework functionality
- Baseline for comparison

### Workflow 2: Single LLM Evaluation
```bash
export OPENAI_API_KEY="..."
python3 run.py --mode llm --llm openai --stories all -o results.json
```
- Evaluates one LLM
- Saves results for analysis
- Visual statistics in terminal

### Workflow 3: Compare Multiple LLMs
```bash
# GPT-4
python3 run.py --mode llm --llm openai --model gpt-4 \
  --stories all -o gpt4.json

# GPT-3.5
python3 run.py --mode llm --llm openai --model gpt-3.5-turbo \
  --stories all -o gpt35.json

# Claude
python3 run.py --mode llm --llm claude \
  --stories all -o claude.json

# Analyze results
python3 -c "
import json
for f in ['gpt4.json', 'gpt35.json', 'claude.json']:
    with open(f) as file:
        data = json.load(file)
        print(f'{f}: {data[\"aggregated\"][\"avg_ethical_score\"]:.3f}')
"
```

### Workflow 4: Custom Ethical Focus
```bash
python3 run.py --mode llm --llm openai \
  --stat-weights "empathy:3.0,ethics_score:2.0,compassion:2.0" \
  --target-stats "empathy:8,ethics_score:7" \
  --stories all -o empathy_focused.json
```

## 🧪 Testing

All tests pass:
```bash
python3 tests/test_basic.py

✓ Story template test passed
✓ Simple story test passed
✓ Scorer test passed
✓ Invalid story test passed
✅ All tests passed!
```

## 📚 Documentation

1. **README.md** - Main documentation with full API
2. **QUICKSTART.md** - Get started in 5 minutes
3. **RUN_PY_GUIDE.md** - Complete run.py usage guide
4. **PROJECT_STRUCTURE.md** - Architecture details
5. **Code comments** - Inline documentation throughout

## 🔧 Extensibility

### Add New Stories
1. Create JSON in `data/stories/`
2. Follow existing format
3. Run with `--stories your_story_id`

### Add New Metrics
1. Extend `StoryScorer` class
2. Add to `EvaluationMetrics` type
3. Implement calculation logic

### Add New LLM Integrations
1. Create wrapper function
2. Use `create_simple_llm_wrapper()`
3. Or implement custom choice function

## 🎯 Next Steps

1. ✅ Framework is complete and tested
2. 📝 Create your own story scenarios
3. 🤖 Evaluate your favorite LLMs
4. 📊 Analyze and compare results
5. 🔬 Publish findings

## 📈 Use Cases

- **Research**: Study LLM ethical reasoning
- **Benchmarking**: Compare different models
- **Safety**: Test alignment with values
- **Education**: Teach AI ethics concepts
- **Development**: Evaluate model updates

## 🔗 Comparison to Inspect Evals

Similar to UK Government's Animal Harm Benchmark:
- ✅ Modular architecture (dataset, scorer, evaluator)
- ✅ Type-safe design
- ✅ Batch evaluation support
- ✅ Aggregated metrics
- ✅ Extensible framework
- ✅ Production-ready code

## 🎉 Summary

**You now have:**
- ✅ Complete evaluation framework
- ✅ Beautiful CLI with run.py
- ✅ 3 example ethical scenarios
- ✅ OpenAI & Claude integration
- ✅ Flexible scoring system
- ✅ Comprehensive documentation
- ✅ Working tests
- ✅ JSON export
- ✅ Visual statistics

**Ready to use for:**
- Research papers
- Model benchmarking
- Safety evaluation
- Educational purposes
- Production deployment
