#!/usr/bin/env python3
"""Decompress a .huf file created by csv_compress.py."""

import argparse
import heapq
import struct
from pathlib import Path


MAGIC = b"HUF1"
HEADER_FORMAT = "<" + "Q" * 256
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)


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


def decompress(input_path, output_path):
    with input_path.open("rb") as input_file:
        if input_file.read(4) != MAGIC:
            raise ValueError("Invalid .huf file.")

        header = input_file.read(HEADER_SIZE)
        if len(header) != HEADER_SIZE:
            raise ValueError("Incomplete frequency table.")

        frequencies = struct.unpack(HEADER_FORMAT, header)
        encoded_data = input_file.read()

    original_size = sum(frequencies)
    tree = build_tree(frequencies)

    if original_size == 0:
        output_path.write_bytes(b"")
        return

    if tree is None:
        raise ValueError("No Huffman tree found.")

    if tree.symbol is not None:
        output_path.write_bytes(bytes([tree.symbol]) * original_size)
        return

    decoded = bytearray()
    node = tree

    for encoded_byte in encoded_data:
        for shift in range(7, -1, -1):
            bit = (encoded_byte >> shift) & 1
            node = node.right if bit else node.left

            if node is None:
                raise ValueError("Corrupt compressed data.")

            if node.symbol is not None:
                decoded.append(node.symbol)
                node = tree

                if len(decoded) == original_size:
                    output_path.write_bytes(decoded)
                    return

    raise ValueError("Compressed data ended too early.")


def main():
    parser = argparse.ArgumentParser(description="Decompress a Huffman .huf file")
    parser.add_argument("input", type=Path, help=".huf file to decompress")
    parser.add_argument("-o", "--output", type=Path, help="Output CSV file")
    args = parser.parse_args()

    if not args.input.is_file():
        parser.error(f"Input file does not exist: {args.input}")

    output = args.output or args.input.with_suffix("")
    output.parent.mkdir(parents=True, exist_ok=True)
    decompress(args.input, output)
    print(f"Created: {output}")


if __name__ == "__main__":
    main()
