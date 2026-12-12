<div align="center">

# 🤖 Phase 10 — LLMs from Scratch

**Build a language model end to end: tokenizer, transformer, training loop, sampling, fine-tuning.**

![Lessons](https://img.shields.io/badge/Lessons-10-0ea5e9?style=flat-square)
![Status](https://img.shields.io/badge/Status-Started-22c55e?style=flat-square)

[⬅ Phase 09](../09-reinforcement-learning/) · [🏠 Curriculum home](../../) · [Phase 11 ➡](../11-llm-engineering/)

</div>

## 🎯 Maqsad (goal)

Build a language model end to end: tokenizer, transformer, training loop, sampling, fine-tuning.

## ✅ Prerequisites

Phase 07.

## 🏁 At the end you can…

> A small GPT you trained yourself, with every component understood.

## 🗺️ Phase map

```mermaid
flowchart LR
    L1["01 Tokenizer BPE from"] --> L2["02 Embeddings and the"] --> L3["03 A GPT block,"] --> L4["04 Training loop and"] --> L5["05 Sampling temperature, top-k,"] --> L6["06 Scaling laws"] --> L7["07 Instruction tuning (SFT)"] --> L8["08 LoRA and parameter-efficient"] --> L9["09 Quantization int8, int4,"] --> L10["10 Evaluating your own"]
```

## 📚 Lessons

| # | Lesson | Status |
| --- | --- | --- |
| 01 | [Tokenizer: BPE from scratch](01-tokenizer/) | 🟢 Shipped |
| 02 | Embeddings and the residual stream | ⚪ Planned |
| 03 | A GPT block, line by line | ⚪ Planned |
| 04 | Training loop and loss curves | ⚪ Planned |
| 05 | Sampling: temperature, top-k, top-p | ⚪ Planned |
| 06 | Scaling laws | ⚪ Planned |
| 07 | Instruction tuning (SFT) | ⚪ Planned |
| 08 | LoRA and parameter-efficient tuning | ⚪ Planned |
| 09 | Quantization: int8, int4, GPTQ intuition | ⚪ Planned |
| 10 | Evaluating your own LLM | ⚪ Planned |

## 📐 How each lesson works

📖 `docs/en.md` → 🔨 `code/` + tests → ❓ `quiz.json` (6 questions) →
🎁 `outputs/` artefact. Build It by hand first, then Use It with the library.
See [LESSON_TEMPLATE.md](../../LESSON_TEMPLATE.md).

---

<div align="center">[⬅ Phase 09](../09-reinforcement-learning/) · [🏠 Home](../../) · [Phase 11 ➡](../11-llm-engineering/)</div>
