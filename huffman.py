"""Deterministic byte-level canonical Huffman compressor. Python 3.9+."""
from collections import Counter
from dataclasses import dataclass
import heapq
import struct
from pathlib import Path

MAGIC = b'HUF1'
HEADER = struct.Struct('>4sQH')  # magic, original byte count, symbol count
ENTRY = struct.Struct('>BB')     # symbol, code length

@dataclass
class Node:
    symbol: int | None = None
    left: object = None
    right: object = None


def code_lengths(data: bytes) -> dict[int, int]:
    freq = Counter(data)
    if not freq:
        return {}
    heap = []
    serial = 0
    for symbol, count in sorted(freq.items()):
        heapq.heappush(heap, (count, symbol, serial, Node(symbol=symbol)))
        serial += 1
    if len(heap) == 1:
        return {heap[0][3].symbol: 1}
    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        parent = Node(left=a[3], right=b[3])
        heapq.heappush(heap, (a[0]+b[0], min(a[1], b[1]), serial, parent))
        serial += 1
    lengths = {}
    def walk(node, depth):
        if node.symbol is not None:
            lengths[node.symbol] = depth
        else:
            walk(node.left, depth+1)
            walk(node.right, depth+1)
    walk(heap[0][3], 0)
    return lengths


def canonical_codes(lengths: dict[int, int]) -> dict[int, tuple[int, int]]:
    code = 0
    prev = 0
    result = {}
    for symbol, length in sorted(lengths.items(), key=lambda item: (item[1], item[0])):
        if not 1 <= length <= 255:
            raise ValueError('Invalid code length')
        code <<= length - prev
        if code >= (1 << length):
            raise ValueError('Invalid prefix code lengths')
        result[symbol] = (code, length)
        code += 1
        prev = length
    return result


def compress(data: bytes) -> bytes:
    lengths = code_lengths(data)
    codes = canonical_codes(lengths)
    out = bytearray(HEADER.pack(MAGIC, len(data), len(lengths)))
    for sym, length in sorted(lengths.items()):
        out.extend(ENTRY.pack(sym, length))
    buffer = 0
    nbits = 0
    for byte in data:
        code, length = codes[byte]
        buffer = (buffer << length) | code
        nbits += length
        while nbits >= 8:
            nbits -= 8
            out.append((buffer >> nbits) & 255)
            buffer &= (1 << nbits) - 1
    if nbits:
        out.append((buffer << (8-nbits)) & 255)
    return bytes(out)


def decompress(blob: bytes) -> bytes:
    if len(blob) < HEADER.size:
        raise ValueError('Truncated header')
    magic, original_size, nsyms = HEADER.unpack_from(blob)
    if magic != MAGIC or nsyms > 256:
        raise ValueError('Invalid file header')
    end = HEADER.size + nsyms * ENTRY.size
    if len(blob) < end:
        raise ValueError('Truncated symbol table')
    lengths = {}
    for i in range(nsyms):
        sym, length = ENTRY.unpack_from(blob, HEADER.size + i * ENTRY.size)
        if sym in lengths:
            raise ValueError('Duplicate symbol')
        lengths[sym] = length
    if original_size == 0:
        if nsyms or len(blob) != end:
            raise ValueError('Invalid empty stream')
        return b''
    if not nsyms:
        raise ValueError('Missing codebook')
    codes = canonical_codes(lengths)
    decoder = {(length, code): sym for sym, (code, length) in codes.items()}
    result = bytearray()
    value = 0
    bits = 0
    for byte in blob[end:]:
        for shift in range(7, -1, -1):
            value = (value << 1) | ((byte >> shift) & 1)
            bits += 1
            sym = decoder.get((bits, value))
            if sym is not None:
                result.append(sym)
                if len(result) == original_size:
                    return bytes(result)
                value = bits = 0
            elif bits > 255:
                raise ValueError('Invalid encoded bitstream')
    raise ValueError('Truncated encoded data')


def main():
    import argparse
    parser = argparse.ArgumentParser(description='Lossless canonical Huffman compression')
    parser.add_argument('mode', choices=['compress', 'decompress'])
    parser.add_argument('source', type=Path)
    parser.add_argument('destination', type=Path)
    args = parser.parse_args()
    raw = args.source.read_bytes()
    output = compress(raw) if args.mode == 'compress' else decompress(raw)
    args.destination.write_bytes(output)
    print(f'{args.mode}: {len(raw)} -> {len(output)} bytes')

if __name__ == '__main__':
    main()
