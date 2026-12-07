"""Reproducible benchmarks: five synthetic corpora, fixed seed, CSV output."""
import csv
import gzip
import math
import random
import statistics
import time
from pathlib import Path
from huffman import compress, decompress, code_lengths

ROOT = Path(__file__).parent
DATA = ROOT / 'data'
RESULTS = ROOT / 'results'

def corpora():
    rng = random.Random(482)
    n = 100000
    return {
        'repeated_A': b'A' * n,
        'english_like': (b'the quick brown fox jumps over the lazy dog. ' * 2300)[:n],
        'skewed_ABC': bytes(rng.choices(b'ABC', weights=[85, 10, 5], k=n)),
        'uniform_256': bytes(range(256)) * (n // 256) + bytes(range(n % 256)),
        'random_bytes': bytes(rng.randrange(256) for _ in range(n)),
    }

def run(repeats=5):
    DATA.mkdir(exist_ok=True)
    RESULTS.mkdir(exist_ok=True)
    rows = []
    for name, data in corpora().items():
        (DATA / (name + '.bin')).write_bytes(data)
        encoded = compress(data)
        assert decompress(encoded) == data
        times_c, times_d = [], []
        for _ in range(repeats):
            start = time.perf_counter()
            compressed = compress(data)
            times_c.append((time.perf_counter() - start) * 1000)
            start = time.perf_counter()
            assert decompress(compressed) == data
            times_d.append((time.perf_counter() - start) * 1000)
        distinct = len(set(data))
        fixed_bits = math.ceil(math.log2(distinct)) if distinct > 1 else (1 if distinct else 0)
        row = {
            'corpus': name, 'original_bytes': len(data), 'huffman_bytes': len(encoded),
            'gzip_bytes': len(gzip.compress(data, mtime=0)),
            'fixed_length_payload_bytes': math.ceil(len(data) * fixed_bits / 8),
            'alphabet_size': distinct,
            'compress_median_ms': round(statistics.median(times_c), 3),
            'decompress_median_ms': round(statistics.median(times_d), 3),
            'huffman_ratio': round(len(encoded) / len(data), 5),
            'round_trip_ok': True,
        }
        rows.append(row)
        print(row)
    with (RESULTS / 'benchmark.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    try:
        import matplotlib.pyplot as plt
        names = [r['corpus'] for r in rows]
        x = range(len(rows))
        fig, ax = plt.subplots(figsize=(10, 5))
        ax.bar([i - .25 for i in x], [r['original_bytes'] for r in rows], width=.25, label='Original')
        ax.bar(x, [r['huffman_bytes'] for r in rows], width=.25, label='Huffman')
        ax.bar([i + .25 for i in x], [r['gzip_bytes'] for r in rows], width=.25, label='gzip')
        ax.set_xticks(list(x), names, rotation=15)
        ax.set_ylabel('Bytes (including file headers)')
        ax.legend()
        fig.tight_layout()
        fig.savefig(RESULTS / 'sizes.png', dpi=160)
        plt.close(fig)
    except ImportError:
        print('matplotlib unavailable; CSV saved without chart')
    return rows

if __name__ == '__main__':
    run()
