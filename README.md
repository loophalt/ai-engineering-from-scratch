<div align="center">

<img src="assets/hero.svg" alt="AI Engineering from Scratch — animated neural network banner" width="100%"/>

# 🧠 AI Engineering from Scratch

### Build every mechanism by hand. *Then* use the library.

**A free, open curriculum — from vectors to agents that ship real work.**

[![Sponsor Hukix](https://img.shields.io/badge/Sponsor-Hukix-ea4aaa?style=for-the-badge&logo=githubsponsors)](https://github.com/sponsors/rootsiemen)
[![License: MIT](https://img.shields.io/badge/License-MIT-22c55e?style=for-the-badge)](LICENSE)
[![Phases](https://img.shields.io/badge/Phases-20-0ea5e9?style=for-the-badge)](#-the-20-phases)
[![Lessons planned](https://img.shields.io/badge/Lessons-196_planned-f59e0b?style=for-the-badge)](#-the-20-phases)
[![Built by Hukix](https://img.shields.io/badge/Built_by-Hukix-111827?style=for-the-badge)](https://hukix.dev)

[🚀 Start learning](#-how-to-start) · [🗺️ Learning paths](#-learning-paths) ·
[📚 The 20 phases](#-the-20-phases) · [🤝 Contribute](CONTRIBUTING.md) ·
[💖 Sponsor](SPONSORS.md)

</div>

---

Most AI courses teach you to call an API. This one teaches you what is
*inside* — by making you build it. Tokenizers, attention, training loops,
RAG, agents: every mechanism first by hand in plain Python, with tests,
then with the libraries professionals use.

Built and maintained by the team behind **[Hukix](https://hukix.dev)** — the
AI coding agent that reads your repository before it writes code — and
[Loophalt](https://github.com/loophalt), open-source security tooling.

## 📐 The lesson contract

Every lesson, no exceptions, ships four things:

```mermaid
flowchart LR
    A["📖 docs/en.md<br/>the idea, from<br/>first principles"] --> B["🔨 code/<br/>built from scratch<br/>+ tests that pass"]
    B --> C["❓ quiz.json<br/>6 questions on<br/>understanding"]
    C --> D["🎁 outputs/<br/>one reusable<br/>artefact you keep"]
```

| Piece | What it is | Why it exists |
| --- | --- | --- |
| 📖 `docs/en.md` | Explanation with only the math you need | Understanding before code |
| 🔨 `code/` | From-scratch implementation + `unittest` tests | If you can't run it, it isn't finished |
| ❓ `quiz.json` | 6 questions, answers explained | Catch fake understanding early |
| 🎁 `outputs/` | Script, template or checklist | Something you reuse at work |

First **Build It** (by hand), then **Use It** (the library) — in that order,
every time.

## 🗺️ The 20 phases

| # | Phase | At the end you can… | Lessons | Status |
| --- | --- | --- | --- | --- |
| 00 | 🛠️ **[Setup & Tooling](phases/00-setup-and-tooling/)** | A reproducible dev environment you can rebuild on any machine in minutes. | 6 | 🟢 Started |
| 01 | 🧮 **[Math Foundations](phases/01-math-foundations/)** | Read a model's equations and know what each symbol is doing. | 10 | 🟢 Started |
| 02 | 📊 **[ML Fundamentals](phases/02-ml-fundamentals/)** | Train, evaluate and honestly compare classical models on real data. | 10 | ⚪ Planned |
| 03 | 🧠 **[Deep Learning Core](phases/03-deep-learning-core/)** | Write a small autograd engine and train networks you fully understand. | 10 | ⚪ Planned |
| 04 | 👁️ **[Computer Vision](phases/04-computer-vision/)** | Ship a vision model that survives data it has never seen. | 10 | ⚪ Planned |
| 05 | 💬 **[NLP: Foundations to Advanced](phases/05-nlp-foundations-to-advanced/)** | Build text pipelines whose failure modes you can predict. | 10 | ⚪ Planned |
| 06 | 🎙️ **[Speech & Audio](phases/06-speech-and-audio/)** | Build a working speech pipeline end to end. | 10 | ⚪ Planned |
| 07 | 🔀 **[Transformers Deep Dive](phases/07-transformers-deep-dive/)** | Implement a transformer from an empty file and explain every line. | 10 | ⚪ Planned |
| 08 | 🎨 **[Generative AI](phases/08-generative-ai/)** | Train a small diffusion model and understand its sampling loop. | 10 | ⚪ Planned |
| 09 | 🎮 **[Reinforcement Learning](phases/09-reinforcement-learning/)** | Train an agent and debug why it does something stupid. | 10 | ⚪ Planned |
| 10 | 🤖 **[LLMs from Scratch](phases/10-llms-from-scratch/)** | A small GPT you trained yourself, with every component understood. | 10 | 🟢 Started |
| 11 | 🏗️ **[LLM Engineering](phases/11-llm-engineering/)** | Ship an LLM feature with evals, guardrails and a cost budget. | 10 | ⚪ Planned |
| 12 | 🌐 **[Multimodal AI](phases/12-multimodal-ai/)** | Build an app that reasons over images and text together. | 10 | ⚪ Planned |
| 13 | 🔌 **[Tools & Protocols](phases/13-tools-and-protocols/)** | Give a model tools it can use safely and verifiably. | 10 | ⚪ Planned |
| 14 | 🕵️ **[Agent Engineering](phases/14-agent-engineering/)** | Build a coding agent that explores, plans, codes and verifies. | 10 | ⚪ Planned |
| 15 | 🌙 **[Autonomous Systems](phases/15-autonomous-systems/)** | Run an agent overnight and trust its morning report. | 10 | ⚪ Planned |
| 16 | 🐝 **[Multi-Agent Systems & Swarms](phases/16-multi-agent-and-swarms/)** | Design a multi-agent system with clear contracts between agents. | 10 | ⚪ Planned |
| 17 | 🏭 **[Infrastructure & Production](phases/17-infrastructure-and-production/)** | Serve a model with measured latency, cost and uptime. | 10 | ⚪ Planned |
| 18 | 🛡️ **[Ethics, Safety & Alignment](phases/18-ethics-safety-alignment/)** | Red-team your own system and write its safety case. | 10 | ⚪ Planned |
| 19 | 🏆 **[Capstone Projects](phases/19-capstone-projects/)** | A shipped AI product with users, evals and a public write-up. | 10 | ⚪ Planned |

## 🗺️ The learning journey

```mermaid
flowchart LR
    A["🛠️ Setup<br/>00"] --> B["🧮 Math<br/>01"] --> C["📊 Classical ML<br/>02"] --> D["🧠 Deep Learning<br/>03"]
    D --> E["👁️ Vision · 💬 NLP · 🎙️ Speech<br/>04-06"] --> F["🔀 Transformers<br/>07"]
    F --> G["🤖 LLMs from Scratch<br/>10"] --> H["🏗️ LLM Engineering<br/>11"]
    H --> I["🔌 Tools & Protocols<br/>13"] --> J["🕵️ Agents<br/>14-16"] --> K["🏆 Capstone<br/>19"]
    F --> L["🎨 Generative · 🎮 RL<br/>08-09"]
    H --> M["🏭 Production · 🛡️ Safety<br/>17-18"]
```

## 🧭 Learning paths

| Path | For | Route |
| --- | --- | --- |
| 🌱 **Beginner** | New to AI | 00 → 01 → 02 → 03 → 07 → 10 → 11 |
| 🤖 **LLM builder** | You train models | 07 → 10 → 11 → 17 → 18 |
| 🕵️ **Agent engineer** | You build agents | 11 → 13 → 14 → 15 → 16 |
| 👁️ **Vision / speech** | Media AI | 03 → 04 → 06 → 12 |
| 🏆 **Capstone** | Portfolio piece | Any 6 phases → 19 |

## 🚀 How to start

```bash
git clone https://github.com/loophalt/ai-engineering-from-scratch.git
cd ai-engineering-from-scratch
python3 phases/00-setup-and-tooling/01-dev-environment/code/check_env.py
python3 -m unittest discover -s phases/01-math-foundations/01-vectors/code -v
```

No GPU needed until Phase 03. No paid APIs anywhere in the core path.

## ❓ FAQ

**Is it really free?** Yes — MIT licensed, free forever. Sponsors fund
maintainer time, never gate content.

**How much math do I need?** School algebra to start. Phase 01 builds the
rest exactly when you need it.

**Python or other languages?** Python for mechanisms; production phases
discuss serving stacks honestly.

**Can I teach from this?** Yes — MIT. Attribution appreciated.

**How do I contribute a lesson?** See [CONTRIBUTING.md](CONTRIBUTING.md) and
[LESSON_TEMPLATE.md](LESSON_TEMPLATE.md). Original writing only.

## 💖 Sponsors

Tiers start at **$50/mo** — Backer to Diamond, plus a Hardware Lab Partner
track. Rate card and hard rules (no lesson-body placements, no
sponsor-authored content): [SPONSORS.md](SPONSORS.md) ·
[BACKERS.md](BACKERS.md).

## 📄 Licence

MIT — see [LICENSE](LICENSE). Learn from it, teach from it, build on it.

<div align="center">

**[Hukix](https://hukix.dev)** · [github.com/loophalt](https://github.com/loophalt) ·
Explore → Plan → Code → Verify

</div>
