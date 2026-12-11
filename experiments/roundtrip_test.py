"""
roundtrip_test.py

Runs the team's Huffman compressor and decompressor (CompAndDecomp/) on every
dataset in corpora/, then records:
  - the actual compressed .huf file size (header included)
  - the actual compression ratio (compressed size / original size)
  - whether decompression restores the original file byte for byte
  - compression and decompression time

A pass count is printed and full results are saved to results/roundtrip_results.csv.
Run from anywhere:  python3 experiments/roundtrip_test.py
"""

import csv
import os
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
CORPORA_DIR = REPO / "corpora"
RESULTS_DIR = REPO / "results"

# Make the compressor and decompressor importable
sys.path.insert(0, str(REPO / "CompAndDecomp"))
from csv_compress import compress      # noqa: E402
from csv_decompress import decompress  # noqa: E402

# Files in corpora/ that are not test data
SKIP = {"README.md", "make_corpora.py"}


def main():
    rows = []

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        for path in sorted(CORPORA_DIR.iterdir()):
            if path.name in SKIP or path.name.startswith(".") or not path.is_file():
                continue

            compressed = tmp / (path.name + ".huf")
            restored = tmp / (path.name + ".restored")

            start = time.perf_counter()
            compress(path, compressed)
            compress_time = time.perf_counter() - start

            start = time.perf_counter()
            decompress(compressed, restored)
            decompress_time = time.perf_counter() - start

            original = path.stat().st_size
            compressed_size = compressed.stat().st_size
            ratio = compressed_size / original if original > 0 else None
            lossless = path.read_bytes() == restored.read_bytes()

            rows.append([path.name, original, compressed_size, ratio,
                         lossless, compress_time, decompress_time])
            
    passed = sum(1 for r in rows if r[4])
    print(f"\nLossless round trips: {passed}/{len(rows)}")

    # Save to CSV
    os.makedirs(RESULTS_DIR, exist_ok=True)
    out_path = RESULTS_DIR / "roundtrip_results.csv"
    with open(out_path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["file", "original_bytes", "huf_bytes", "huf_ratio",
                         "lossless", "compress_seconds", "decompress_seconds"])
        for name, original, size, ratio, ok, tc, td in rows:
            writer.writerow([name, original, size,
                             f"{ratio:.4f}" if ratio is not None else "n/a",
                             ok, f"{tc:.4f}", f"{td:.4f}"])
    print(f"Saved {out_path}")


if __name__ == "__main__":
    main()

