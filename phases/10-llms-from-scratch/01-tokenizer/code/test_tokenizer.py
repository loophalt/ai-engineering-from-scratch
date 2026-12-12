import unittest

from tokenizer import BPETokenizer

CORPUS = "the cat sat on the mat the cat ate the rat " * 20


class TestBPE(unittest.TestCase):
    def setUp(self):
        self.tok = BPETokenizer().train(CORPUS, vocab_size=60)

    def test_roundtrip(self):
        text = "the cat sat"
        self.assertEqual(self.tok.decode(self.tok.encode(text)), text)

    def test_frequent_word_merges(self):
        # "the" appears constantly, so it should collapse to few tokens.
        self.assertLessEqual(len(self.tok.encode_word("the")), 2)

    def test_ids_within_vocab(self):
        for i in self.tok.encode("the rat ate"):
            self.assertGreaterEqual(i, 0)
            self.assertLess(i, len(self.tok.vocab))

    def test_vocab_size_respected(self):
        self.assertLessEqual(len(self.tok.vocab), 60)


if __name__ == "__main__":
    unittest.main()
