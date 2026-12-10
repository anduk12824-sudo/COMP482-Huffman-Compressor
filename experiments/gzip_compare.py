"""
gzip_compare.py

Compresses every test file in corpora/ with gzip (level 9) and records the
original size, gzip size and ratio. Results are printed and saved to
results/gzip_results.csv.

Run from anywhere:  python3 gzip_compare.py

"""

import csv
import gzip
import os

# Folders, worked out relative to this file so it runs from anywhere
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
CORPORA_DIR = os.path.join(REPO, "corpora")
RESULTS_DIR = os.path.join(REPO, "results")

# Files in corpora/ that are not test data
SKIP = {"README.md", "make_corpora.py"}


def gzip_size(path):
    """Return the number of bytes the file becomes after gzip (level 9)."""
    with open(path, "rb") as f:
        data = f.read()
    compressed = gzip.compress(data, compresslevel=9)
    return len(compressed)


def main():
    rows = []

    for name in sorted(os.listdir(CORPORA_DIR)):
        path = os.path.join(CORPORA_DIR, name)
        if name in SKIP or name.startswith(".") or not os.path.isfile(path):
            continue

        original = os.path.getsize(path)
        compressed = gzip_size(path)

        # Ratio = compressed / original (lower is better).
        # An empty file has no ratio: dividing by 0 is undefined.
        ratio = compressed / original if original > 0 else None

        rows.append([name, original, compressed, ratio])

    # Print a readable table
    print(f"{'file':<18}{'original':>10}{'gzip':>10}{'ratio':>10}")
    for name, original, compressed, ratio in rows:
        ratio_text = f"{ratio:.3f}" if ratio is not None else "n/a"
        print(f"{name:<18}{original:>10}{compressed:>10}{ratio_text:>10}")

    # Save to CSV for the report and the main benchmark
    os.makedirs(RESULTS_DIR, exist_ok=True)
    out_path = os.path.join(RESULTS_DIR, "gzip_results.csv")
    with open(out_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["file", "original_bytes", "gzip_bytes", "gzip_ratio"])
        for name, original, compressed, ratio in rows:
            writer.writerow([name, original, compressed,
                             f"{ratio:.4f}" if ratio is not None else "n/a"])
    print(f"\nSaved {out_path}")


if __name__ == "__main__":
    main()