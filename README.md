# Do Prompting Strategies Generalize Across Languages?
### A Cross-Lingual Comparison of Zero-Shot, Few-Shot, and Chain-of-Thought Prompting on English and Turkish MMLU

**Akdeniz University – Computer Engineering Department**  
Şevval Yöntem (20230808622) · Ecenur Soybelli (20230808604)

---

## Overview

This project explores a question that most NLP benchmarking studies overlook: do prompting strategies that work well in English hold up in other languages? We test zero-shot, few-shot, and chain-of-thought (CoT) prompting on both English and Turkish versions of the MMLU benchmark, comparing accuracy across strategies and subject domains. Statistical significance is assessed using McNemar tests and bootstrap confidence intervals.

---

## Repository Structure
mmlu-crosslingual/
├── src/
│   ├── load_data.py       # Loads EN and TR MMLU from HuggingFace
│   ├── prompting.py       # Builds prompts for all 3 strategies, calls Groq API
│   ├── evaluate.py        # Runs the experiment, records predictions
│   ├── statistics.py      # McNemar tests + 95% bootstrap CIs
│   └── visualize.py       # Produces all result figures
├── results/               # Auto-generated figures and CSV
├── main.py                # Run this to reproduce everything
├── requirements.txt
└── README.md

---

## Datasets

| Dataset | Source | Description |
|---------|--------|-------------|
| English MMLU | `cais/mmlu` (HuggingFace) | 57 academic subjects, original English |
| Turkish MMLU | `malhajar/mmlu_tr-v0.2` (HuggingFace) | Turkish translation of MMLU |

Both datasets are loaded automatically — no manual downloads needed.

---

## Prompting Strategies

| Strategy | What it does |
|----------|-------------|
| Zero-Shot | Task description + question, no examples |
| Few-Shot | 3 example Q&A pairs provided before the question |
| Chain-of-Thought (CoT) | "Let's think step by step" added to the question |

---

## Requirements

- Python 3.10+
- Groq API key (free at [console.groq.com](https://console.groq.com))

```bash
pip install -r requirements.txt
```

Required libraries:
datasets, groq, pandas, scipy, matplotlib,
seaborn, numpy, tqdm, statsmodels, python-dotenv

---

## Setup

1. Clone the repo:
```bash
git clone https://github.com/ecesybll/mmlu-crosslingual.git
cd mmlu-crosslingual
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the root folder:
GROQ_API_KEY=your_groq_api_key_here

---

## Running the Project

```bash
python main.py
```

This will:
1. Download EN and TR MMLU samples from HuggingFace
2. Query the Groq API (llama-3.1-8b-instant) under all 3 prompting conditions
3. Save predictions to `results/all_results.csv`
4. Run McNemar tests and compute bootstrap confidence intervals
5. Generate and save figures to `results/`

We used `n_samples=25` per subject for the final results. You can lower this to `n_samples=10` in `main.py` for a quicker test run.

---

## Results

**Accuracy by strategy and language:**

| Strategy | English | Turkish |
|----------|---------|---------|
| Zero-Shot | 0.640 | 0.304 |
| Few-Shot | 0.352 | 0.272 |
| CoT | 0.388 | 0.236 |

Zero-shot outperformed both few-shot and CoT in English, which was unexpected. In Turkish, all three strategies converged to similarly low accuracy, with CoT performing worst — consistent with our hypothesis that reasoning chain quality degrades in lower-resource languages.

**Generated figures:**
- `fig1_grouped_bar.png` — Accuracy per category (STEM, Humanities, Social Sciences) by language
- `fig2_heatmap.png` — Per-subject EN vs TR accuracy difference
- `fig3_ci_plot.png` — 95% bootstrap confidence intervals per strategy and language

---

## Evaluation

- McNemar tests (α = 0.05) for pairwise strategy comparisons within each language
- 95% bootstrap confidence intervals for each accuracy estimate
- Results broken down by MMLU macro-categories: STEM, Humanities, Social Sciences

---

## Notes

- `.env` is gitignored — do not commit your API key
- `results/` is also gitignored — run `main.py` to regenerate outputs
- Model: `llama-3.1-8b-instant` via Groq API