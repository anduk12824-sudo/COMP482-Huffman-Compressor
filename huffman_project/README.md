# COMP 482 — Huffman File Compressor

Python 3.10+; no third-party dependencies for the compressor, tests, or CSV benchmarks. Optional `matplotlib` for a PNG chart.

## Run

From the project directory:

```bash
python huffman.py compress data/english_like.bin compressed.huf
python huffman.py decompress compressed.huf restored.bin
python -m unittest discover -s tests -v
python benchmark.py
```

`benchmark.py` generates all five deterministic sample corpora under `data/` and writes `results/benchmark.csv`. Install matplotlib (`pip install matplotlib`) before running if you want `results/sizes.png`.

## Format

`HUF1` magic (4 bytes), original length (8-byte unsigned big endian), symbol count (2-byte unsigned big endian), then `(symbol, code length)` byte pairs sorted by symbol, followed by canonical Huffman bitstream padded with zero bits to a whole byte. This is a pedagogical in-memory compressor; do not use it on untrusted multi-gigabyte files. Decoding stops at the declared original byte count.

## Analysis

Frequency count O(n), heap tree O(k log k), canonical code assignment O(k log k), encoding O(B) where B is the number of output bits, decoding O(B) for bit-by-bit processing. Space O(n + k + output), where k <= 256. Fixed-length baseline measures *payload only* (not a serialized dictionary); gzip includes its real format overhead.

## Team contribution tracking
All five team members share responsibility for algorithm design, implementation, testing, experimentation, and report writing. The assigned leadership roles help organize responsibilities and coordinate the successful completion of the project.
