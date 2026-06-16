```markdown
# Contributing to NovaReasoner

Thank you for your interest in contributing to NovaReasoner! We welcome contributions from the community.

## How to Contribute

### 1. Reporting Bugs
- Open an issue with a clear title and description.
- Include steps to reproduce the bug.
- Mention your environment (Python version, OS, hardware).

### 2. Suggesting Features
- Open an issue with the tag "enhancement".
- Clearly describe the feature and why it would be useful.

### 3. Submitting Code Changes (Pull Requests)
1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to your branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Development Setup

```bash
uv venv --python 3.12
source .venv/Scripts/activate
uv pip install -r requirements.txt
uv pip install -r requirements-dev.txt  # if you create one
```

### Code Style
- Follow PEP 8
- Use type hints where appropriate
- Keep functions focused and well-documented

### Testing
Run the full test suite before submitting:
```bash
python benchmark.py
python main.py
```

### License
By contributing, you agree that your contributions will be licensed under the MIT License.

---

