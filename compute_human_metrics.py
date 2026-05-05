import json
import argparse
from collections import Counter
import os

def compute_metrics(jsonl_path):
    if not os.path.exists(jsonl_path):
        print(f"Error: File {jsonl_path} not found.")
        return

    results = []
    with open(jsonl_path, "r") as f:
        for line in f:
            if line.strip():
                try:
                    results.append(json.loads(line))
                except json.JSONDecodeError:
                    continue

    total = len(results)
    if total == 0:
        print("No valid results found in file.")
        return

    winning_methods = [r["winning_method"] for r in results]
    counts = Counter(winning_methods)

    # Methods involved (usually clip and prod_hybrid)
    methods = sorted([m for m in counts.keys() if m != "Tie"])
    
    print(f"\n{'='*50}")
    print(f"Evaluation Summary: {os.path.basename(jsonl_path)}")
    print(f"Total Queries Evaluated: {total}")
    print(f"{'='*50}\n")

    print(f"{'Method':<20} | {'Wins':<10} | {'Win Rate (%)':<15}")
    print("-" * 50)
    for method in methods:
        win_count = counts[method]
        win_rate = (win_count / total) * 100
        print(f"{method:<20} | {win_count:<10} | {win_rate:.2f}%")

    tie_count = counts.get("Tie", 0)
    tie_rate = (tie_count / total) * 100
    print(f"{'Tie':<20} | {tie_count:<10} | {tie_rate:.2f}%")

    # Win rate excluding ties (Head-to-head)
    h2h_total = total - tie_count
    if h2h_total > 0:
        print(f"\nHead-to-Head Performance (Excluding Ties):")
        print("-" * 50)
        for method in methods:
            win_count = counts[method]
            h2h_rate = (win_count / h2h_total) * 100
            print(f"{method:<20} | {h2h_rate:.2f}%")

    print(f"\n{'='*50}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Compute metrics from human evaluation results.")
    parser.add_argument("file", help="Path to the .jsonl results file")
    args = parser.parse_args()

    compute_metrics(args.file)
