#!/usr/bin/env python3
"""Compress a CSV file using a custom Huffman encoder."""

import argparse
import heapq
import struct
from pathlib import Path


MAGIC = b"HUF1"
HEADER_FORMAT = "<" + "Q" * 256


class Node:
    def __init__(self, frequency, symbol=None, left=None, right=None):
        self.frequency = frequency
        self.symbol = symbol
        self.left = left
        self.right = right

    def __lt__(self, other):
        return self.frequency < other.frequency


def build_tree(frequencies):
    heap = [Node(count, byte) for byte, count in enumerate(frequencies) if count]
    if not heap:
        return None

    heapq.heapify(heap)
    while len(heap) > 1:
        left = heapq.heappop(heap)
        right = heapq.heappop(heap)
        heapq.heappush(heap, Node(
            left.frequency + right.frequency,
            left=left,
            right=right,
        ))
    return heap[0]


def create_codes(node, prefix="", codes=None):
    if codes is None:
        codes = {}

    if node.symbol is not None:
        codes[node.symbol] = prefix or "0"
        return codes

    create_codes(node.left, prefix + "0", codes)
    create_codes(node.right, prefix + "1", codes)
    return codes


def compress(input_path, output_path):
    data = input_path.read_bytes()
    frequencies = [0] * 256

    for byte in data:
        frequencies[byte] += 1

    tree = build_tree(frequencies)
    codes = create_codes(tree) if tree else {}

    with output_path.open("wb") as output:
        output.write(MAGIC)
        output.write(struct.pack(HEADER_FORMAT, *frequencies))

        current_byte = 0
        bit_count = 0

        for byte in data:
            for bit in codes[byte]:
                current_byte = (current_byte << 1) | int(bit)
                bit_count += 1

                if bit_count == 8:
                    output.write(bytes([current_byte]))
                    current_byte = 0
                    bit_count = 0

        if bit_count:
            current_byte <<= 8 - bit_count
            output.write(bytes([current_byte]))


def main():
    parser = argparse.ArgumentParser(description="Compress a CSV with Huffman coding")
    parser.add_argument("input", type=Path, help="CSV file to compress")
    parser.add_argument("-o", "--output", type=Path, help="Output .huf file")
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f"Input file does not exist: {args.input}")

    output = args.output or args.input.with_name(args.input.name + ".huf")
    output.parent.mkdir(parents=True, exist_ok=True)
    compress(args.input, output)
    print(f"Created: {output}")


if __name__ == "__main__":
    main()
