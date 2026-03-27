# Contributing to {PACKAGE_NAME}

Thank you for contributing! Please follow these guidelines:

## Development Setup

```bash
git clone https://github.com/user/{PACKAGE_NAME}.git
cd {PACKAGE_NAME}
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

## Code Standards

- Follow PEP 8 (enforced by Ruff)
- Use type hints (checked by MyPy)
- Write tests for all features
- Maintain >80% code coverage

## Commit Messages

Use conventional commits:
- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation
- `test:` - Tests
- `refactor:` - Code refactoring
- `chore:` - Maintenance

## Pull Request Process

1. Fork and create a feature branch
2. Make your changes
3. Run tests: `pytest`
4. Format code: `ruff format .`
5. Check linting: `ruff check .`
6. Submit PR with description
