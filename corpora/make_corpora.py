"""
make_corpora.py

Generates the synthetic and edge-case test files for the Huffman project.
Run it from anywhere:  python make_corpora.py
It writes every file into the same folder as this script (corpora/).

The seed is fixed, so running it again produces byte-for-byte identical files.
"""

import os
import random

SEED = 42
LENGTH = 100_000                                  # characters in skewed.txt and random.txt
RANDOM_ALPHABET = "abcdefghijklmnopqrstuvwxyz "   # 26 lowercase letters + space
SKEWED_SYMBOLS = ["a", "b"]
SKEWED_WEIGHTS = [95, 5]                          # 95% 'a', 5% 'b'
SINGLE_CHAR_LENGTH = 1_000
TINY_TEXT = "hello"

# Folder this script lives in, so output always lands in corpora/
HERE = os.path.dirname(os.path.abspath(__file__))


def write_file(name, text):
    """Write text to corpora/<name> as plain ASCII and print its size."""
    path = os.path.join(HERE, name)
    with open(path, "w", encoding="ascii", newline="") as f:
        f.write(text)
    print(f"{name:<18} {os.path.getsize(path):>8} bytes")


def main():
    random.seed(SEED)

    # Edge cases
    write_file("empty.txt", "")                                # 0 bytes
    write_file("single_char.txt", "a" * SINGLE_CHAR_LENGTH)    # only one distinct symbol (k = 1)
    write_file("tiny.txt", TINY_TEXT)                          # header overhead case

    # Uniform random text: every character equally likely (worst case for Huffman)
    random_text = "".join(random.choice(RANDOM_ALPHABET) for _ in range(LENGTH))
    write_file("random.txt", random_text)

    # Highly skewed text: one character dominates (best case for Huffman)
    skewed_text = "".join(random.choices(SKEWED_SYMBOLS, weights=SKEWED_WEIGHTS, k=LENGTH))
    write_file("skewed.txt", skewed_text)


if __name__ == "__main__":
    main()