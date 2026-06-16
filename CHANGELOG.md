```markdown
# Changelog

## [2.8] - 2026-06-16
### Added
- Broad Knowledge Module with vector database (ChromaDB + Sentence Transformers)
- Smart Router that automatically routes between grounded reasoning and broad knowledge queries
- Initial knowledge seeding with general facts
- Dual-path architecture (Grounded + Broad)

### Changed
- Updated main.py to include broad knowledge tests
- Improved reason() method with intelligent routing
- Enhanced logging and console output

### Fixed
- Various indentation and import issues
- Knowledge module initialization flow

### Known Limitations
- Goal-reaching success rate in embodied tasks remains 0% (active area)
- Knowledge base is still small (will be expanded)

## [2.7] - 2026-06
### Added
- Multi-agent collaboration in PhysicsWorld
- Real block stacking and liquid flow simulation
- Persistent replay buffer and world model training

## [2.0] - 2026-05
### Initial Hybrid Release
- Neural World Model
- Causal Graph
- Symbolic Engine + SAT Solver
- Embodied physics environment

---

## [Unreleased]
### In Progress
- Goal-reaching improvements
- Pygame real-time GUI
- Expanded knowledge base (200+ facts)
- GPU support

```

---