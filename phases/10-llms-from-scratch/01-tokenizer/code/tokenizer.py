"""A byte-pair-encoding (BPE) tokenizer, built from scratch.

Language models do not read text — they read token ids. BPE learns a
vocabulary by repeatedly merging the most frequent adjacent pair of
symbols. This is the same idea GPT-style tokenizers use, kept small
enough to read in one sitting.
"""
from collections import Counter


def _pairs(word):
    return Counter(zip(word, word[1:]))


class BPETokenizer:
    def __init__(self):
        self.merges = []          # ordered list of (a, b) merges
        self.vocab = {}           # token string -> id

    # ---------- training ----------
    def train(self, text, vocab_size=300):
        # Start from characters; </w> marks end of word.
        words = Counter(tuple(list(w) + ["</w>"]) for w in text.split())
        symbols = set()
        for w in words:
            symbols.update(w)
        while len(symbols) < vocab_size:
            counts = Counter()
            for word, freq in words.items():
                for pair, n in _pairs(word).items():
                    counts[pair] += n * freq
            if not counts:
                break
            best = counts.most_common(1)[0][0]
            self.merges.append(best)
            symbols.add("".join(best))
            words = Counter({self._merge_word(w, best): f for w, f in words.items()})
        self.vocab = {tok: i for i, tok in enumerate(sorted(symbols))}
        return self

    @staticmethod
    def _merge_word(word, pair):
        out, i = [], 0
        while i < len(word):
            if i < len(word) - 1 and (word[i], word[i + 1]) == pair:
                out.append(word[i] + word[i + 1])
                i += 2
            else:
                out.append(word[i])
                i += 1
        return tuple(out)

    # ---------- encode / decode ----------
    def encode_word(self, word):
        symbols = list(word) + ["</w>"]
        for pair in self.merges:            # apply merges in learned order
            symbols = list(self._merge_word(tuple(symbols), pair))
        return symbols

    def encode(self, text):
        ids = []
        for word in text.split():
            for tok in self.encode_word(word):
                ids.append(self.vocab.get(tok, self.vocab.get("</w>", 0)))
        return ids

    def decode(self, ids):
        inv = {i: t for t, i in self.vocab.items()}
        text = "".join(inv[i] for i in ids)
        return text.replace("</w>", " ").strip()


if __name__ == "__main__":
    corpus = "the cat sat on the mat the cat ate the rat " * 20
    tok = BPETokenizer().train(corpus, vocab_size=60)
    ids = tok.encode("the cat sat")
    print("tokens:", [tok.encode_word(w) for w in "the cat sat".split()])
    print("ids:", ids)
    print("roundtrip:", tok.decode(ids))
