# Huffman Compression Benchmark

## Objective

Evaluate the compression efficiency of Huffman encoding
compared to fixed-length encoding across multiple datasets.

## Requirements

- Python 3
- Matplotlib
- Git

## Setup

1. Clone or update the project repository.
2. Ensure the datasets are present in the corpora folder.
3. Install Matplotlib using:

   python -m pip install matplotlib

## Running the Experiment

From the main project directory, execute:

    python benchmark.py

The script automatically analyzes each supported dataset
in the corpora folder.

## Experimental Procedure

1. Read each dataset as raw bytes.
2. Record the original file size.
3. Count the frequency of each unique symbol.
4. Calculate the fixed-length encoding size.
5. Calculate the theoretical Huffman encoding size
   using a min-heap.
6. Calculate percentage savings and compression ratios.
7. Export the results to a CSV file.
8. Generate visualizations.

## Output Files

All results are saved in the results folder:

- benchmark_results.csv
- huffman_savings.png
- file_size_comparison.png
- compression_ratio.png

## Reproducibility

The .gitattributes file prevents Git from modifying
dataset line endings across operating systems.

Results are reported individually for each dataset.

Identical input files produce identical theoretical
encoding sizes and compression ratios.

## Current Limitations

The current benchmark calculates theoretical Huffman
and fixed-length payload sizes without metadata or
header overhead.

Actual compressed file sizes, compression times,
decompression times, and lossless recovery verification
will require integration with the Huffman compressor.

The current results cover the five real-world datasets.
Synthetic datasets and edge cases will be included
when they become available.