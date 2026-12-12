# Artefact: tokenizer field notes

- Token count is a property of (text × tokenizer), never text alone.
- Budget prompts in tokens with the *target model's* tokenizer.
- Rare words, code, and non-English text cost more tokens per idea.
- Whitespace is content: leading spaces change tokenization.
- When a model miscounts letters, remember it sees tokens, not characters.
