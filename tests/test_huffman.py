import random
import unittest
from huffman import compress, decompress, code_lengths, canonical_codes

class HuffmanTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(decompress(compress(b'')), b'')
    def test_single_symbol(self):
        self.assertEqual(decompress(compress(b'Z' * 1000)), b'Z' * 1000)
    def test_all_symbols(self):
        data = bytes(range(256)) * 4
        self.assertEqual(decompress(compress(data)), data)
    def test_text(self):
        data = 'Huffman coding: café ☕'.encode('utf-8')
        self.assertEqual(decompress(compress(data)), data)
    def test_random(self):
        rng = random.Random(482)
        for n in [1, 2, 3, 7, 31, 256, 4096]:
            data = bytes(rng.randrange(256) for _ in range(n))
            self.assertEqual(decompress(compress(data)), data)
    def test_prefix_free(self):
        codes = canonical_codes(code_lengths(b'mississippi'))
        strings = [format(code, f'0{length}b') for code, length in codes.values()]
        for i, a in enumerate(strings):
            for j, b in enumerate(strings):
                if i != j:
                    self.assertFalse(b.startswith(a))
    def test_deterministic(self):
        self.assertEqual(compress(b'banana'), compress(b'banana'))
    def test_corruption(self):
        with self.assertRaises(ValueError):
            decompress(b'garbage')
        with self.assertRaises(ValueError):
            decompress(compress(b'banana')[:10])

if __name__ == '__main__':
    unittest.main()
