import argparse
from .detector import preprocess_lines, find_near_duplicates

def main():
    parser = argparse.ArgumentParser(description="Detect near-duplicate lines in a file using thefuzz.")
    parser.add_argument("input_file", help="Path to the input file")
    parser.add_argument("-t", "--threshold", type=int, default=90, help="Similarity threshold (default: 90)")
    args = parser.parse_args()

    with open(args.input_file, "r", encoding="utf-8") as f:
        lines = f.readlines()
    lines = preprocess_lines(lines)
    results = find_near_duplicates(lines, args.threshold)
    if results:
        results.sort(key=lambda x: x[2], reverse=False)  # Sort by score, highest first
        print(f"Near-duplicate lines (threshold={args.threshold}):")
        for i, j, score, line1, line2 in results:
            print(f"Line {i} <-> Line {j} (Score: {score}):\n  '{line1}'\n  '{line2}'\n")
    else:
        print("No near-duplicate lines found.")
