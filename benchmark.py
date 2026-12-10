import os
import math
import csv
import time
import heapq
import matplotlib.pyplot as plt
from collections import Counter
from pathlib import Path

CORPORA_DIR = Path(__file__).resolve().parent / "corpora"
RESULTS_DIR = Path(__file__).resolve().parent / "results"

RESULTS_DIR.mkdir(exist_ok=True)

def calculate_huffman_bits(frequencies):
    heap = list(frequencies.values())
    heapq.heapify(heap)

    if len(heap) == 0:
        return 0

    if len(heap) == 1:
        return heap[0]

    total_bits = 0

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        combined = first + second
        total_bits += combined

        heapq.heappush(heap, combined)

    return total_bits

def analyze_file(file_path):
    data = file_path.read_bytes()

    original_size = len(data)
    frequencies = Counter(data)
    unique_symbols = len(frequencies)

    if unique_symbols == 0:
        bits_per_symbol = 0
    elif unique_symbols == 1:
        bits_per_symbol = 1
    else:
        bits_per_symbol = math.ceil(math.log2(unique_symbols))

    fixed_length_bits = original_size * bits_per_symbol
    fixed_length_bytes = math.ceil(fixed_length_bits / 8)

    huffman_bits = calculate_huffman_bits(frequencies)
    huffman_bytes = math.ceil(huffman_bits / 8)

    if fixed_length_bits > 0:
        huffman_savings = (1 - huffman_bits / fixed_length_bits) * 100
    else:
        huffman_savings = None

    if original_size > 0:
        compression_ratio = huffman_bytes / original_size
        original_savings = (1 - compression_ratio) * 100
    else:
        compression_ratio = None
        original_savings = None

    return {
        "dataset": file_path.name,
        "original_size": original_size,
        "unique_symbols": unique_symbols,
        "bits_per_symbol": bits_per_symbol,
        "fixed_length_bits": fixed_length_bits,
        "fixed_length_bytes": fixed_length_bytes,
        "huffman_bits": huffman_bits,
        "huffman_bytes": huffman_bytes,
        "huffman_savings_percent": round(huffman_savings, 2) if huffman_savings is not None else None,
        "compression_ratio": round(compression_ratio, 4) if compression_ratio is not None else None,
        "original_savings_percent": round(original_savings, 2) if original_savings is not None else None
    }

def analyze_corpora():
    results = []

    for file_path in sorted(CORPORA_DIR.iterdir()):
        if file_path.is_file() and file_path.suffix in [".txt", ".c", ".html", ".log"]:
            result = analyze_file(file_path)
            results.append(result)

    return results

def save_results(results):
    output_path = RESULTS_DIR / "benchmark_results.csv"

    fieldnames = [
        "dataset",
        "original_size",
        "unique_symbols",
        "bits_per_symbol",
        "fixed_length_bits",
        "fixed_length_bytes",
        "huffman_bits",
        "huffman_bytes",
        "huffman_savings_percent",
        "compression_ratio",
        "original_savings_percent" 
    ]

    with open(output_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Results saved to: {output_path}")

def generate_graphs(results):
    datasets = [result["dataset"] for result in results]
    savings = [
        result["huffman_savings_percent"]
        if result["huffman_savings_percent"] is not None
        else float("nan")
        for result in results
    ]

    plt.figure(figsize=(10, 6))
    plt.bar(datasets, savings, color="steelblue")

    plt.title("Huffman Savings vs Fixed-Length Encoding")
    plt.xlabel("Dataset")
    plt.ylabel("Payload Savings (%)")
    plt.ylim(0, 100)
    plt.xticks(rotation=30, ha="right")

    for i, value in enumerate(savings):
        if math.isfinite(value):
            plt.text(i, value + 1, f"{value:.2f}%", ha="center")
        else:
            plt.text(i, 1, "N/A", ha="center")

    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "huffman_savings.png", dpi=300)
    plt.close()

    print("Huffman savings graph generated.")

    original_sizes = [result["original_size"] for result in results]
    fixed_sizes = [result["fixed_length_bytes"] for result in results]
    huffman_sizes = [result["huffman_bytes"] for result in results]

    x = list(range(len(datasets)))
    width = 0.25

    plt.figure(figsize=(12, 6))

    plt.bar([i - width for i in x], original_sizes,
            width, label="Original", color="gray")

    plt.bar(x, fixed_sizes,
            width, label="Fixed-Length Payload", color="orange")

    plt.bar([i + width for i in x], huffman_sizes,
            width, label="Huffman Payload", color="steelblue")

    plt.title("File Size Comparison")
    plt.xlabel("Dataset")
    plt.ylabel("Size (Bytes, Symmetric Log Scale)")
    plt.xticks(x, datasets, rotation=30, ha="right")
    plt.yscale("symlog", linthresh=1)
    plt.legend()

    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "file_size_comparison.png", dpi=300)
    plt.close()

    print("File size comparison graph generated.")

    ratios = [
        result["huffman_bytes"] / result["original_size"]
        if result["original_size"] > 0 else float("nan")
        for result in results
    ]

    plt.figure(figsize=(10, 6))
    plt.bar(datasets, ratios, color="seagreen")

    plt.title("Huffman Payload Compression Ratio")
    plt.xlabel("Dataset")
    plt.ylabel("Huffman Payload / Original Size")
    plt.ylim(0, 1.1)

    plt.axhline(y=1, color="red", linestyle="--",
                label="Original Size")

    for i, value in enumerate(ratios):
        if math.isfinite(value):
            plt.text(i, value + 0.02, f"{value:.3f}", ha="center")

    plt.xticks(rotation=30, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(RESULTS_DIR / "compression_ratio.png", dpi=300)
    plt.close()

    print("Compression ratio graph generated.")

def main():
    print("Huffman Compression Benchmark")
    print("-----------------------------")

    results = analyze_corpora()

    for result in results:
        print(f"\nDataset: {result['dataset']}")
        print(f"Original size: {result['original_size']} bytes")
        print(f"Unique symbols: {result['unique_symbols']}")
        print(f"Bits per symbol: {result['bits_per_symbol']}")
        print(f"Fixed-length size: {result['fixed_length_bytes']} bytes")
        print(f"Huffman payload size: {result['huffman_bytes']} bytes")
        if result["huffman_savings_percent"] is not None:
            print(f"Huffman savings: {result['huffman_savings_percent']}%")
        else:
            print("Huffman savings: N/A")

    save_results(results)
    generate_graphs(results)


if __name__ == "__main__":
    main()