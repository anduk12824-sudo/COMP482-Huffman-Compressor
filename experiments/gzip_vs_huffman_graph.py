"""
gzip_vs_huffman_graph.py

Draws a grouped bar chart comparing the theoretical Huffman payload ratio
(from results/benchmark_results.csv) with the gzip ratio
(from results/gzip_results.csv) for each dataset.

Run both benchmark.py and gzip_compare.py first, then:
    python3 experiments/gzip_vs_huffman_graph.py

Output: results/gzip_vs_huffman.png
"""

import csv
import os

import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
RESULTS_DIR = os.path.join(os.path.dirname(HERE), "results")

EXCLUDE = {"empty.txt", "tiny.txt"}


def read_ratios(filename, name_col, ratio_col):
    """Return {dataset name: ratio} from a results CSV, skipping blanks/n/a."""
    ratios = {}
    with open(os.path.join(RESULTS_DIR, filename), newline="") as f:
        for row in csv.DictReader(f):
            value = row[ratio_col]
            if value not in ("", "n/a"):
                ratios[row[name_col]] = float(value)
    return ratios


def main():
    huffman = read_ratios("benchmark_results.csv", "dataset", "compression_ratio")
    gzip = read_ratios("gzip_results.csv", "file", "gzip_ratio")

    # Datasets present in both files, minus the excluded edge cases
    datasets = sorted((set(huffman) & set(gzip)) - EXCLUDE)

    x = list(range(len(datasets)))
    width = 0.38

    plt.figure(figsize=(11, 6))
    plt.bar([i - width / 2 for i in x], [huffman[d] for d in datasets],
            width, label="Huffman (theoretical payload)", color="steelblue")
    plt.bar([i + width / 2 for i in x], [gzip[d] for d in datasets],
            width, label="gzip (level 9, full file)", color="darkorange")

    # Value labels on top of each bar
    for i, d in enumerate(datasets):
        plt.text(i - width / 2, huffman[d] + 0.01, f"{huffman[d]:.3f}",
                 ha="center", fontsize=8)
        plt.text(i + width / 2, gzip[d] + 0.01, f"{gzip[d]:.3f}",
                 ha="center", fontsize=8)

    plt.axhline(y=1, color="red", linestyle="--", label="Original size")
    plt.title("Compression Ratio: Huffman vs gzip (lower is better)")
    plt.xlabel("Dataset")
    plt.ylabel("Compressed size / Original size")
    plt.ylim(0, 1.3)
    plt.xticks(x, datasets, rotation=30, ha="right")
    plt.legend(loc="upper left", ncol=3)
    plt.tight_layout()

    out_path = os.path.join(RESULTS_DIR, "gzip_vs_huffman.png")
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()