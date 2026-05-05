# Klydo Human Evaluation Tool

A streamlined evaluation interface for assessing fashion search quality. This tool allows human annotators to perform pairwise comparisons between different search retrieval methods (e.g., `clip` vs `prod_hybrid`).

## Features
- **Pairwise Evaluation**: Blinded comparison between two search methods.
- **Visual & Textual Context**: Displays product images alongside metadata (name, brand, category, price).
- **IAA Focused**: Configured to run a set of 50 Inter-Annotator Agreement (IAA) queries.
- **Progress Tracking**: Automatically resumes from the last evaluated query.

## Setup Instructions

### 1. Install Dependencies
Ensure you have Python installed, then run:
```bash
pip install -r requirements.txt
```

### 2. Run the Evaluation App
Launch the Streamlit interface:
```bash
streamlit run streamlit_eval.py
```

### 3. Compute Metrics
After collecting results, run the analysis script:
```bash
python3 compute_human_metrics.py human_eval_results_final.jsonl
```

## Data Structure
- `detailed_search_results_final.json`: Contains the top-5 search results for various queries across different methods.
- `iaa_queries_50.txt`: A filtered list of 50 queries used for current evaluation batch.
- `human_eval_results_final.jsonl`: Output file where evaluations are saved (ignored by git).
- Please share this file with the task organiser once the evaluations are completed.
