# ConnectBench: An LLM Benchmark for NYT Connections Puzzles

## Overview

ConnectBench is a benchmark to evaluate large language models (LLMs) on NYT Connections puzzles, where 16 words are grouped into 4 themed sets of 4. It tests abstract reasoning, pattern recognition, and semantic grouping, revealing LLMs' strengths and weaknesses in nuanced connections. Built for fun and AI practice, it offers a dataset, evaluation scripts, and a leaderboard.

## Features

- **Dataset**: 200–500 NYT Connections puzzles in JSON/CSV, with words, groups, and optional theme explanations.
- **Evaluation**: Python scripts to measure full/partial accuracy, mistake types, and efficiency (tokens/time).
- **Prompts**: Zero-shot, chain-of-thought, or multi-shot prompts; supports variations like distractors or multi-turn gameplay.
- **Leaderboard**: Ranks models (e.g., GPT-4, Llama, Grok) by puzzle-solving success.
- **Extensible**: Add puzzles, tasks (e.g., puzzle generation), or multilingual adaptations.

## Motivation

ConnectBench is a playful project to explore AI benchmarking, focusing on the engaging NYT Connections game. It aims to:
- Practice Python, data processing, and LLM evaluation.
- Analyze LLMs' reasoning on creative tasks.
- Share a fun, open-source tool with the AI community.

## Installation

1. Clone the repo:
   ```bash
   git clone https://github.com/yourusername/connectbench.git
   cd connectbench
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. (Optional) Add API keys for closed models (e.g., OpenAI) in `.env`.

## Usage

1. **Collect Data**:
   - Run `scripts/collect_puzzles.py` to scrape/load puzzles (follow NYT terms).
   - Output: `data/puzzles.json`.
2. **Evaluate Models**:
   ```bash
   python scripts/evaluate.py --model gpt-4 --puzzle-dir data/puzzles
   ```
   - Supports Hugging Face, vLLM, or APIs.
   - Results in `results/leaderboard.csv`.
3. **Visualize**:
   - Use `scripts/plot_results.py` for performance graphs.

## Methodology

1. **Scope**:
   - Focus: Grouping accuracy, optional reasoning, or distractor handling.
   - Metrics: Full puzzle success (4/4 groups), partial accuracy, error types.
   - Puzzle count: 200–500 (robust, like existing benchmarks with 200–651).
   - Variations: Standard (16 words), extended, or multi-turn.
2. **Data**:
   - Source: NYT Connections archives (since June 2023) via ethical scraping (e.g., BeautifulSoup, Selenium) or public datasets.
   - Format: JSON/CSV with `puzzle_id`, `words`, `groups`, `explanations`.
   - Clean: Consistent case, no duplicates.
   - Augment: Add distractors, verified via embeddings.
3. **Prompts & Evaluation**:
   - Prompts: Zero-shot ("Group these 16 words..."), CoT, or multi-shot.
   - Scoring: Exact/fuzzy matching; handle invalid outputs.
   - Automation: Python with pandas, json; vary temperature, runs.
4. **Models**:
   - Test: Open-source (Llama, Mistral), closed (GPT-4, Claude, Grok), random baseline (~0%).
   - Infra: Local (vLLM) or cloud (APIs); batch process.
   - Analyze: By difficulty (yellow=easy, purple=hard) or category type.
5. **Validation**:
   - Human baseline: 10–20 solvers for comparison.
   - Bias check: Avoid data contamination; test for leaks.
6. **Sharing**:
   - GitHub: Dataset, code, leaderboard, README.
   - Report: Submit to arXiv or conferences (e.g., EMNLP).
   - Community: Share on X, Reddit, Hugging Face.
   - Ethics: Credit NYT; note English-only, cultural bias.

**Timeline**: 1–2 weeks data collection, 2–4 weeks implementation. **Tools**: Python, Jupyter, Git. **Budget**: $50–500 for APIs (free for open models).

## Related Work

Inspired by:
- *Connecting the Dots* (Hyungjoo Chae, June 2024): 200 puzzles, GPT-4 at 20–30% vs. human 80% (arXiv, ACL).
- *NYT-Connections* (Teun van der Lugt, Dec 2024): 358 puzzles, GPT-4o at 40–50% (arXiv).
- Lech Mazur (Mar 2025): 651 puzzles, o3-pro at 87.3%, Grok 4 leads (GitHub).
- Andrei’s Benchmark (Mar 2025): 267 puzzles, GPT-4 Turbo at 31% (GitHub).
- Jacob Matson’s Eval-Connections: 11 hard puzzles (GitHub).
- Aakash Gokhale’s AAAI paper (Jan 2024): Puzzle generation (complementary).

LLMs struggle (50–70% failure on hard puzzles), suggesting room for innovation in multi-lingual or agentic solving.

## Contributing

Contributions welcome! Add puzzles, metrics, or models. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT License. See [LICENSE](LICENSE).

## Acknowledgements

- NYT Connections for the puzzle inspiration.
- Built for fun with AI tools and community spirit.