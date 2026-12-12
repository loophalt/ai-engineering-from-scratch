# 01 — Tokenizer: BPE from scratch

## The problem

A language model reads **token ids**, not text. Split by characters and
sequences get long and meaningless; split by words and the vocabulary
explodes with every typo. Byte-pair encoding (BPE) finds the middle:
frequent chunks become single tokens, rare words break into pieces.

## Build It

BPE training is one idea repeated: **merge the most frequent adjacent pair**.

```mermaid
flowchart LR
    A["🔤 Start: characters<br/>t h e </w>"] --> B["🔢 Count adjacent pairs<br/>weighted by word frequency"]
    B --> C["🔗 Merge the top pair<br/>t+h → th"]
    C --> D{"vocab<br/>big enough?"}
    D -- no --> B
    D -- yes --> E["📚 Vocabulary + ordered merges"]
    E --> F["🔢 Encode: apply merges in order"]
    F --> G["📝 Decode: join, </w> → space"]
```

The `</w>` marker records word endings, so `cat` at a word's end differs
from `cat` inside `catsup`. Merge **order** is the model: encoding replays
merges in the exact order they were learned.

```python
tok = BPETokenizer().train(corpus, vocab_size=60)
tok.encode_word("the")     # ['the</w>'] — frequent word, one token
tok.decode(tok.encode("the cat sat"))   # 'the cat sat'
```

Run it: `python3 code/tokenizer.py`, tests: `python3 -m unittest discover -s code -v`

## Use It

Production tokenizers (tiktoken, SentencePiece) run this same algorithm at
byte level with vocabularies of 50k-200k. The consequences you can now
predict: rare words cost more tokens, code and non-English text tokenize
less efficiently, and "how many tokens is this?" is a property of the
tokenizer, not the text.

## Failure modes

- **Unknown words** — character-level start means nothing is truly unknown;
  worst case a word becomes single characters. Word-level tokenizers fail
  here instead.
- **Whitespace sensitivity** — leading spaces attach to tokens in real BPE,
  so `" cat"` and `"cat"` differ. Prompts are sensitive to this.
- **Vocab size trade-off** — bigger vocab, shorter sequences, but a larger
  embedding table and rarer tokens trained less.

## Check yourself

Take `quiz.json`. You can now: explain BPE training, why merge order
matters, and why token counts vary by language and content type.
