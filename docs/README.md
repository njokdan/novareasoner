```markdown
# NovaReasoner Documentation

**Version**: 2.8  
**Last Updated**: June 2026

## Table of Contents
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Core Features](#core-features)
- [Reasoning Modes](#reasoning-modes)
- [Architecture](#architecture)
- [Adding Knowledge](#adding-knowledge)
- [Extending the System](#extending-the-system)
- [Troubleshooting](#troubleshooting)

---

## Installation

```bash
uv venv --python 3.12
source .venv/Scripts/activate

uv pip install -r requirements.txt
```

---

## Quick Start

```bash
python main.py
```

This runs all reasoning modes: Embodied, Causal, Commonsense, Abstract, and Broad Knowledge.

---

## Core Features

- **Multi-Agent Embodied Reasoning**: Two agents collaborate in a physics world (stacking blocks, managing spills).
- **Causal Interventions**: Explicit "do" operations on variables like gravity and support.
- **Verifiable Logic**: SAT solver for syllogisms and counterexamples.
- **Broad Knowledge**: Vector-based retrieval + generation (ChromaDB + Sentence Transformers).
- **Online Learning**: Persistent world model and replay buffer.

---

## Reasoning Modes

| Mode          | Query Type     | Example Query                                      | Output Type                  |
|---------------|----------------|----------------------------------------------------|------------------------------|
| Embodied      | `embodied`     | Navigate safely...                                 | Multi-agent simulation       |
| Causal        | `causal`       | What if gravity...                                 | Intervention outcome         |
| Commonsense   | `commonsense`  | block_tower                                        | Stability prediction         |
| Abstract      | `abstract`     | All birds can fly...                               | SAT/UNSAT + debate           |
| Broad         | `broad`        | What is the capital of Japan?                      | Retrieved + generated answer |

---

## Architecture

- **Neural**: `SimpleWorldModel` (PyTorch) + Replay Buffer
- **Symbolic**: `SymbolicEngine` + `LogicSolver` (PySAT)
- **Causal**: `CausalGraph`
- **Knowledge**: `KnowledgeModule` (vector DB)
- **Controller**: `NovaReasonerAgent` with smart router

---

## Adding Knowledge

```python
agent.knowledge.add_knowledge([
    "New fact 1 here...",
    "New fact 2 here..."
])
```

---

## Extending the System

- Add new facts to knowledge base
- Modify physics rules in `environments/physics_env.py`
- Extend router keywords in `agent.py`
- Improve world model architecture in `world_model.py`

---

## Troubleshooting

- **Slow Broad Knowledge**: Use the lightweight version (already active).
- **IndentationError**: Check consistent 4-space indentation.
- **ModuleNotFound**: Run `uv pip install -r requirements.txt` again.

For issues, open a GitHub discussion.
```

---