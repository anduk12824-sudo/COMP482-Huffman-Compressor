# Corpora 

This folder holds the test files used to evaluate our Huffman compressor against fixed-length
coding and gzip. Each file is listed below with its source and the reason it was 
included. 

All files are plain text. Results are reported **per file**, not as an average, as the 
Canterbury Corpus maintainers recommend. 

## Summary
 
| # | Corpus | File | Source | Size (bytes) |
|---|--------|------|--------|--------------|
| 1 | English prose | `alice29.txt` | Canterbury Corpus | 152089 |
| 2 | Technical writing | `lcet10.txt` | Canterbury Corpus | 426754 |
| 3 | C source code | `fields.c` | Canterbury Corpus | 11150 |
| 4 | HTML markup | `cp.html` | Canterbury Corpus | 24603 |
| 5 | Real system log | `linux.log` | Loghub (Linux dataset) | 2349686 |
| S1 | Highly skewed text | `skewed.txt` | Generated | 100000 |
| S2 | Uniform random text | `random.txt` | Generated (fixed seed) | 100000 |
| E1 | Empty file | `empty.txt` | Generated | 0 |
| E2 | Single repeated character | `single_char.txt` | Generated | 1000 |
| E3 | Tiny file | `tiny.txt` | Generated | 5 |
 
## Real-world corpora
 
### 1. English prose — `alice29.txt`
- **Source:** Canterbury Corpus, https://corpus.canterbury.ac.nz/
- **Content:** Text of *Alice's Adventures in Wonderland*.
- **Why included:** Natural English text has uneven letter frequencies: spaces and
  common letters like `e` and `t` appear far more often than `q` or `z`.
- **Expectation:** Huffman should clearly beat fixed-length coding. gzip should beat
  Huffman because prose repeats whole words and phrases, which single-character
  Huffman cannot use.
 
### 2. Technical writing — `lcet10.txt`
- **Source:** Canterbury Corpus
- **Why included:** A second, larger English sample with a different style, to check
  whether the prose results hold across different writing.
- **Expectation:** Similar to `alice29.txt`.
 
### 3. C source code — `fields.c`
- **Source:** Canterbury Corpus
- **Why included:** Code uses a different character mix (brackets, semicolons,
  indentation) and repeats keywords.
- **Expectation:** Huffman beats fixed-length. Repeated keywords and indentation
  should give gzip a larger advantage.
 
### 4. HTML markup — `cp.html`
- **Source:** Canterbury Corpus
- **Why included:** Markup repeats tags and attribute names many times.
- **Expectation:** A large gap between Huffman and gzip, because the repetition is
  mostly whole strings, not single characters.
 
### 5. Real system log — `linux.log`
- **Source:**  Loghub (linux dataset) https://zenodo.org/records/8196385/files/Linux.tar.gz?download=1
- **Why included:** This is the use case that motivated the project: storing large volumes of text logs. Logs repeat timestamps, severity labels, and messages. 
- **Expectation:** Strong savings over fixed-length. gzip should do best here
  because log lines repeat long substrings.
 
## Synthetic corpora
 
These are produced by `make_corpora.py` so anyone can rebuild them exactly.
 
### S1. Highly skewed text — `skewed.txt`
- **How made:** 100,000 characters chosen at random, 80% 'a' and 20% 'b', seed 42.
- **Why included:** Best case for Huffman. A very common character gets a very short code.
- **Expectation:** Huffman far smaller than fixed-length.
 
### S2. Uniform random text — `random.txt`
- **How made:** 100,000 characters chosen uniformly at random from the 26 lowercase letters plus space, seed 42.
- **Why included:** Worst case for Huffman. When every symbol is about equally
  common, variable-length codes have nothing to exploit.
- **Expectation:** Huffman close to fixed-length. Once header overhead is counted,
  Huffman's output may be slightly larger.
 
## Edge cases
 
| File | Content | What it tests |
|------|---------|---------------|
| `empty.txt` | Nothing (0 bytes) | Compressor and decompressor handle empty input without crashing |
| `single_char.txt` | One character repeated, e.g. `aaaa...` | Only one distinct symbol (k = 1), which needs special handling in both Huffman and fixed-length |
| `tiny.txt` | A few bytes | Header overhead can make the "compressed" file larger than the original |

## How to reproduce 
1. Download alice29.txt, lcet10.txt, fields.c and cp.html from the Canterbury Corpus
   (https://corpus.canterbury.ac.nz/) and place them in this folder.
2. From this folder, run: python make_corpora.py
   (Generated with Python 3.15.3.)
   
## Sources and licenses
- **Canterbury Corpus.** University of Canterbury, New Zealand. Created in 1997 as a
  benchmark for lossless compression.
- **Loghub.** J. Zhu, S. He, P. He, J. Liu, M. R. Lyu, "Loghub: A Large Collection of System Log Datasets for AI-driven Log Analytics,"     ISSRE 2023.
