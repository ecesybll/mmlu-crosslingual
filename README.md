\# Do Prompting Strategies Generalize Across Languages?

\### A Cross-Lingual Comparison of Zero-Shot, Few-Shot, and Chain-of-Thought Prompting on English and Turkish MMLU



\*\*Akdeniz University – Computer Engineering Department\*\*  

Şevval Yöntem (20230808622) · Ecenur Soybelli (20230808604)



\---



\## Overview



This project investigates whether prompting strategy rankings remain stable

across English and Turkish. We compare three strategies — zero-shot, few-shot,

and chain-of-thought (CoT) — on the MMLU benchmark and its Turkish translation,

analyzing accuracy per strategy and subject domain with statistical testing.



\---



\## Repository Structure

mmlu-crosslingual/

├── src/

│   ├── load\_data.py       # HuggingFace dataset loading (EN + TR MMLU)

│   ├── prompting.py       # Prompt builders for all 3 strategies + API calls

│   ├── evaluate.py        # Run experiments, collect predictions

│   ├── statistics.py      # McNemar tests + bootstrap confidence intervals

│   └── visualize.py       # All figures (bar chart, heatmap, CI plot)

├── results/               # Output figures and CSV (auto-generated)

├── data/                  # Reserved for local data cache

├── main.py                # Entry point — runs everything end to end

├── requirements.txt

└── README.md



\---



\## Datasets



| Dataset | Source | Description |

|---------|--------|-------------|

| English MMLU | `cais/mmlu` (HuggingFace) | 57 academic subjects, original English |

| Turkish MMLU | `malhajar/mmlu\_tr-v0.2` (HuggingFace) | Turkish translation of MMLU |



No manual data collection required — both datasets are fetched automatically.



\---



\## Prompting Strategies



| Strategy | Description |

|----------|-------------|

| Zero-Shot | Task instruction + question only, no examples |

| Few-Shot | 3 in-context question-answer examples before the target question |

| Chain-of-Thought (CoT) | "Let's think step by step" appended to the question |



\---



\## Requirements



\- Python 3.10+

\- OpenAI API key (GPT-4o-mini used for inference)



Install all dependencies:



```bash

pip install -r requirements.txt

```



\*\*Required libraries:\*\*

datasets, openai, pandas, scipy, matplotlib,

seaborn, numpy, tqdm, statsmodels, python-dotenv



\---



\## Setup



1\. Clone the repository:

```bash

git clone https://github.com/ecesybll/mmlu-crosslingual.git

cd mmlu-crosslingual

```



2\. Create a virtual environment and activate it:

```bash

python -m venv venv

venv\\Scripts\\activate        # Windows

source venv/bin/activate     # macOS / Linux

```



3\. Install dependencies:

```bash

pip install -r requirements.txt

```



4\. Add your API key — create a `.env` file in the root folder:

OPENAI\_API\_KEY=your\_api\_key\_here



\---



\## Running the Project



```bash

python main.py

```



This will:

1\. Load English and Turkish MMLU samples from HuggingFace

2\. Run all 3 prompting strategies via the OpenAI API

3\. Save raw results to `results/all\_results.csv`

4\. Run McNemar tests and bootstrap confidence intervals

5\. Generate and save all figures to `results/`



To reduce API cost during testing, set `n\_samples=10` in `main.py`.



\---



\## Sample Output



\*\*Accuracy by strategy and language (example):\*\*



| Strategy | English | Turkish |

|----------|---------|---------|

| Zero-Shot | 0.71 | 0.58 |

| Few-Shot | 0.74 | 0.62 |

| CoT | 0.78 | 0.61 |



\*\*Generated figures:\*\*

\- `fig1\_grouped\_bar.png` — Accuracy per category (STEM, Humanities, Social Sciences) across languages

\- `fig2\_heatmap.png` — Per-subject EN vs TR accuracy difference heatmap

\- `fig3\_ci\_plot.png` — 95% bootstrap confidence intervals per strategy and language



\---



\## Evaluation



\- \*\*McNemar tests\*\* (α = 0.05) for pairwise strategy comparisons within each language

\- \*\*95% bootstrap confidence intervals\*\* for each accuracy score

\- Analysis split by MMLU macro-categories: STEM, Humanities, Social Sciences



\---



\## Notes



\- `.env` is excluded from version control via `.gitignore` — never commit your API key

\- Results CSV is also excluded to avoid large file uploads

\- The model used is `gpt-4o-mini` (cost-efficient, strong multilingual performance)



Kaydedip kapattıktan sonra GitHub'a push et:

cmdgit add README.md

git commit -m "Add project README"

git push

GitHub'da repo sayfana girince README otomatik ana sayfada görünecek. 🎉You said: şu readme içeriğini tek bir kutuda yapar mısınşu readme içeriğini tek bir kutuda yapar mısın21:30Claude responded: mmlu-crosslingual/Hazırlandı README içeriğini tek kutuda sunmak içinHazırlandı README içeriğini tek kutuda sunmak içinmarkdown# Do Prompting Strategies Generalize Across Languages?

\### A Cross-Lingual Comparison of Zero-Shot, Few-Shot, and Chain-of-Thought Prompting on English and Turkish MMLU



\*\*Akdeniz University – Computer Engineering Department\*\*  

Şevval Yöntem (20230808622) · Ecenur Soybelli (20230808604)



\---



\## Overview



This project investigates whether prompting strategy rankings remain stable across English and Turkish.

We compare three strategies — zero-shot, few-shot, and chain-of-thought (CoT) — on the MMLU benchmark

and its Turkish translation, analyzing accuracy per strategy and subject domain with statistical testing.



\---



\## Repository Structure

mmlu-crosslingual/

├── src/

│   ├── load\_data.py       # HuggingFace dataset loading (EN + TR MMLU)

│   ├── prompting.py       # Prompt builders for all 3 strategies + API calls

│   ├── evaluate.py        # Run experiments, collect predictions

│   ├── statistics.py      # McNemar tests + bootstrap confidence intervals

│   └── visualize.py       # All figures (bar chart, heatmap, CI plot)

├── results/               # Output figures and CSV (auto-generated)

├── data/                  # Reserved for local data cache

├── main.py                # Entry point — runs everything end to end

├── requirements.txt

└── README.md



\---



\## Datasets



| Dataset | Source | Description |

|---------|--------|-------------|

| English MMLU | `cais/mmlu` (HuggingFace) | 57 academic subjects, original English |

| Turkish MMLU | `malhajar/mmlu\_tr-v0.2` (HuggingFace) | Turkish translation of MMLU |



No manual data collection required — both datasets are fetched automatically.



\---



\## Prompting Strategies



| Strategy | Description |

|----------|-------------|

| Zero-Shot | Task instruction + question only, no examples |

| Few-Shot | 3 in-context question-answer examples before the target question |

| Chain-of-Thought (CoT) | "Let's think step by step" appended to the question |



\---



\## Requirements



\- Python 3.10+

\- OpenAI API key (GPT-4o-mini used for inference)



Install all dependencies:



```bash

pip install -r requirements.txt

```



Required libraries:

datasets, openai, pandas, scipy, matplotlib,

seaborn, numpy, tqdm, statsmodels, python-dotenv



\---



\## Setup



1\. Clone the repository:

```bash

git clone https://github.com/ecesybll/mmlu-crosslingual.git

cd mmlu-crosslingual

```



2\. Create a virtual environment and activate it:

```bash

python -m venv venv

venv\\Scripts\\activate        # Windows

source venv/bin/activate     # macOS / Linux

```



3\. Install dependencies:

```bash

pip install -r requirements.txt

```



4\. Add your API key — create a `.env` file in the root folder:

OPENAI\_API\_KEY=your\_api\_key\_here



\---



\## Running the Project



```bash

python main.py

```



This will:

1\. Load English and Turkish MMLU samples from HuggingFace

2\. Run all 3 prompting strategies via the OpenAI API

3\. Save raw results to `results/all\_results.csv`

4\. Run McNemar tests and bootstrap confidence intervals

5\. Generate and save all figures to `results/`



To reduce API cost during testing, set `n\_samples=10` in `main.py`.



\---



\## Sample Output



\*\*Accuracy by strategy and language (example):\*\*



| Strategy | English | Turkish |

|----------|---------|---------|

| Zero-Shot | 0.71 | 0.58 |

| Few-Shot | 0.74 | 0.62 |

| CoT | 0.78 | 0.61 |



\*\*Generated figures:\*\*

\- `fig1\_grouped\_bar.png` — Accuracy per category (STEM, Humanities, Social Sciences) across languages

\- `fig2\_heatmap.png` — Per-subject EN vs TR accuracy difference heatmap

\- `fig3\_ci\_plot.png` — 95% bootstrap confidence intervals per strategy and language



\---



\## Evaluation



\- \*\*McNemar tests\*\* (α = 0.05) for pairwise strategy comparisons within each language

\- \*\*95% bootstrap confidence intervals\*\* for each accuracy score

\- Analysis split by MMLU macro-categories: STEM, Humanities, Social Sciences



\---



\## Notes



\- `.env` is excluded from version control via `.gitignore` — never commit your API key

\- Results CSV is also excluded to avoid large file uploads

\- The model used is `gpt-4o-mini` (cost-efficient, strong multilingual performance)

