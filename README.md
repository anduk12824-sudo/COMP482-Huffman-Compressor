# Lossless Text and Log File Compression Using Huffman Coding

COMP 482 group project. A byte-level Huffman compressor and decompressor in
Python, evaluated on ten datasets against fixed-length encoding and gzip.

**Team:** Andrew Azarian, Alexander Jones, Riley White, Leon Keshishyan, Andrew Garcia

## Repository layout

| Path | Contents |
|------|----------|
| `CompAndDecomp/csv_compress.py` | Huffman compressor (writes a `.huf` file) |
| `CompAndDecomp/csv_decompress.py` | Huffman decompressor (restores the original file) |
| `corpora/` | The ten test datasets, `make_corpora.py`, and a README describing each file |
| `benchmark.py` | Theoretical Huffman vs fixed-length benchmark (see `BENCHMARK.md`) |
| `experiments/gzip_compare.py` | gzip (level 9) comparison |
| `experiments/gzip_vs_huffman_graph.py` | Huffman vs gzip comparison chart |
| `experiments/roundtrip_test.py` | Actual compressed sizes, lossless check, and timing for every dataset |
| `results/` | CSV results and graphs produced by the scripts above |

## Requirements

- Python 3 (use `python3` on macOS/Linux, `python` on Windows)
- Matplotlib, for the graphs: `python3 -m pip install matplotlib`

Everything else uses the Python standard library.

## Compress and decompress a file

The compressor works on any file, read as raw bytes.

```
python3 CompAndDecomp/csv_compress.py corpora/alice29.txt -o alice29.txt.huf
python3 CompAndDecomp/csv_decompress.py alice29.txt.huf -o alice29_restored.txt
```

Each `.huf` file starts with a 2,052-byte header that the decompressor uses to rebuild the Huffman tree.

## Running the experiments

Run each command from the top folder of the repository. Each one is a single command.

| Experiment | Command | Output |
|------------|---------|--------|
| Regenerate the synthetic and edge-case datasets | `python3 corpora/make_corpora.py` | files in `corpora/` |
| Theoretical Huffman vs fixed-length benchmark | `python3 benchmark.py` | `results/benchmark_results.csv` and 3 graphs |
| gzip comparison | `python3 experiments/gzip_compare.py` | `results/gzip_results.csv` |
| Huffman vs gzip chart | `python3 experiments/gzip_vs_huffman_graph.py` | `results/gzip_vs_huffman.png` |
| Actual compression, lossless check and timing | `python3 experiments/roundtrip_test.py` | `results/roundtrip_results.csv` |

Run `benchmark.py` and `gzip_compare.py` before the chart script, since the chart
reads their CSV files.

The four Canterbury Corpus files and `linux.log` are downloaded datasets; see
`corpora/README.md` for their sources.