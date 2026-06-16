```markdown
# NovaReasoner v2.8

**A Lightweight Hybrid Neurosymbolic Multi-Agent System for Grounded + Broad Reasoning**

A fully local, CPU-only framework that combines **neural world models**, **symbolic SAT solving**, **causal interventions**, **multi-agent collaboration**, and **broad knowledge retrieval** — built to address and surpass limitations in current LLMs.

![License](https://img.shields.io/badge/License-MIT-blue.svg) 
![Python](https://img.shields.io/badge/Python-3.12-blue) 
![Platform](https://img.shields.io/badge/Platform-Windows%20CPU-green)
![Hybrid](https://img.shields.io/badge/Architecture-Neurosymbolic-purple)

---

## ✨ Key Features

- **Multi-Agent Embodied Reasoning** — Two agents collaborate in real-time for tower stacking and liquid management
- **Real Physics Simulation** — Dynamic stacking, coffee spilling, growing puddles, and collapse mechanics
- **Causal Reasoning** — Explicit interventions ("what if gravity/support removed?")
- **Verifiable Logic** — SAT solver for abstract and commonsense tasks
- **Broad Knowledge** — Fast vector retrieval + generation across general topics (new in v2.8)
- **Online Learning** — Persistent replay buffer and world model training
- **Runs on CPU** — Optimized for laptops (tested on Core i5)

---

## 🚀 Quick Start

```bash
# 1. Navigate to project
cd novareasoner

# 2. Setup environment
uv venv --python 3.12
source .venv/Scripts/activate

# 3. Install dependencies
uv pip install -r requirements.txt

# 4. Run full demo (all reasoning modes)
python main.py
```

---

## 📊 Latest Performance (Core i5 CPU)

- **Embodied**: Tower heights up to **65+ blocks**, strong multi-agent collaboration
- **World Model Loss**: ~0.9085 (improving with training)
- **Broad Knowledge**: Fast and accurate retrieval + generation
- **Full Benchmark Time**: ~35 seconds
- **Success Rate (Goal Navigation)**: Currently 0% (active area of improvement)

---

## Project Structure

```
novareasoner/
├── main.py                    # Main demo with smart router
├── benchmark.py               # Evaluation suite
├── requirements.txt
├── core/
│   ├── agent.py               # Smart router + core logic
│   ├── knowledge_module.py    # Broad knowledge (new)
│   ├── world_model.py
│   ├── causal_graph.py
│   ├── symbolic_engine.py
│   └── logic_solver.py
├── environments/
│   └── physics_env.py
├── knowledge_db/              # Persistent vector store
└── docs/
```

---

## Comparison with Leading LLMs

| Capability                  | NovaReasoner v2.8              | Claude / GPT / Gemini       | Winner          |
|-----------------------------|--------------------------------|-----------------------------|-----------------|
| Grounded Physics            | Real simulation + learning     | Verbal description only     | NovaReasoner    |
| Causal Interventions        | Explicit & verifiable          | Often inconsistent          | NovaReasoner    |
| Logical Verifiability       | SAT solver guarantees          | Statistical approximation   | NovaReasoner    |
| Persistent Learning         | Yes (replay buffer)            | Stateless                   | NovaReasoner    |
| **Breadth of Knowledge**    | **Strong & expanding**         | Extremely broad             | **Competitive** |
| Resource Requirements       | Laptop CPU only                | Heavy compute / API         | NovaReasoner    |

**NovaReasoner now competes in both depth (grounded reasoning) and breadth.**

---

## Citation

```bibtex
@software{novareasoner2026,
  title = {NovaReasoner: Lightweight Hybrid Neurosymbolic Multi-Agent System},
  author = {Daniel N.},
  year = {2026},
  url = {https://github.com/njokdan/novareasoner}
}
```

---

## 🔮 Roadmap

- [ ] Improve goal-reaching success rate in embodied tasks
- [ ] Expand knowledge base significantly
- [ ] Add real-time GUI (Pygame)
- [ ] 3D physics integration
- [ ] arXiv paper submission
- [ ] Full open-source release with tutorials

---

**Built locally on a Dell Core i5 • Fully private • Verifiable**

---

