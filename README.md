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

## Data Structure
- `detailed_search_results_final.json`: Contains the top-5 search results for various queries across different methods.
- `iaa_queries_50.txt`: A filtered list of 50 queries used for current evaluation batch.
- `human_eval_results_final.jsonl`: Output file where evaluations are saved (ignored by git).

## Evaluation Criteria
Annotators assess results based on:
1. **Visual Relevance**: How well the product images match the query.
2. **Textual Relevance**: How well the metadata matches the search terms.
