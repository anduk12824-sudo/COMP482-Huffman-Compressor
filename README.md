# Copora 

This file holds the test files used to evaluate our Huffman compressor against fixed-length
coding and gzip. Each file is listed below with its source and the reason it was 
included. 

All files are plain text. Results are reported **per file**, not as an average, as the 
Canterbury Corpus maintainers recommend. 

## Summary
 
| # | Corpus | File | Source | Size (bytes) |
|---|--------|------|--------|--------------|
| 1 | English prose | `alice29.txt` | Canterbury Corpus | [TBD] |
| 2 | Technical writing | `lcet10.txt` | Canterbury Corpus | [TBD] |
| 3 | C source code | `fields.c` | Canterbury Corpus | [TBD] |
| 4 | HTML markup | `cp.html` | Canterbury Corpus | [TBD] |
| 5 | Real system log | `[TBD]` | ___ | [TBD] |
| S1 | Highly skewed text | `skewed.txt` | Generated | [TBD] |
| S2 | Uniform random text | `random.txt` | Generated (fixed seed) | [TBD] |
| E1 | Empty file | `empty.txt` | Generated | 0 |
| E2 | Single repeated character | `single_char.txt` | Generated | [TBD] |
| E3 | Tiny file | `tiny.txt` | Generated | [TBD] |
 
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
 
### 5. Real system log — `[TBD]`
- **Source:**  ([TBD: which dataset and file])
- **Why included:** ____
- **Expectation:** Strong savings over fixed-length. gzip should do best here
  because log lines repeat long substrings.
 
## Synthetic corpora
 
These are produced by `make_corpora.py` so anyone can rebuild them exactly.
 
### S1. Highly skewed text — `skewed.txt`
- **How made:** [TBD: e.g. 95% one character, 5% a second character], [TBD] characters long, seed [TBD].
- **Why included:** Best case for Huffman. A very common character gets a very short code.
- **Expectation:** Huffman far smaller than fixed-length.
 
### S2. Uniform random text — `random.txt`
- **How made:** Letters and spaces chosen uniformly at random, [TBD] characters long, seed [TBD].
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
 
## Sources and licenses
 
- **Canterbury Corpus.** University of Canterbury, New Zealand. Created in 1997 as a
  benchmark for lossless compression.
