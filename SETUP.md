# Python Development Environment Setup

This workspace is configured as a professional Python development environment.

## Configuration Overview

### Python Installation
- **Version**: Python 3.12.1
- **Location**: `C:\Program Files\Python312`
- **System PATH**: Configured ✓

### Virtual Environment
- **Location**: `.venv/`
- **Activation**: `.venv\Scripts\activate` (Windows)
- **Intended Use**: Project-specific dependencies

### Tools Installed

#### Linting & Code Quality
- **Ruff** (v0.15.7) - Modern, fast Python linter following latest PEP standards
- **Black** (v26.3.1) - Code formatter (PEP 8 compliant)
- **PyLint** - Additional static analysis
- **MyPy** - Static type checking (strict mode enabled)

#### Build & Packaging
- **Build** - Python build system
- **Setuptools** - Package distribution
- **Wheel** - Binary package distribution
- **pip-tools** - Dependency management

#### VS Code Extensions
- **Python** (ms-python.python) - Python language support
- **Ruff** (charliermarsh.ruff) - Ruff integration in VS Code
- **Code Spell Checker** (streetsidesoftware.code-spell-checker) - Spell checking
- **Markdown All in One** (yzhang.markdown-all-in-one) - Markdown support

### Configuration Files

#### `.vscode/settings.json`
- Python formatter: Ruff
- Max line length: 100 characters
- Auto-format on save: Enabled
- Type checking mode: Strict
- Spellcheck enabled for Python, Markdown, JSON, YAML

#### `ruff.toml`
- Target version: Python 3.12
- Linting rules: Comprehensive (E, W, F, I, PL, RUF, etc.)
- Code style: Black-compatible

#### `pyproject.toml`
- Modern Python project configuration
- Build system: setuptools + wheel
- Configured for Python 3.12
- Includes Ruff, Black, MyPy, and pytest configuration

#### `.gitignore`
- Standard Python ignores
- Virtual environment exclusion
- IDE files (.vscode, .idea)
- Cache and build directories

## Quick Start

### Activate Virtual Environment
```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Development Dependencies
```powershell
pip install -r requirements-dev.txt
```

### Run Linting
```powershell
ruff check .
```

### Format Code
```powershell
ruff format .
black .
```

### Type Checking
```powershell
mypy src/
```

## VS Code Integration

- **Auto-format on save**: ✓ Enabled (Ruff)
- **Spell checking**: ✓ Enabled (English)
- **Type checking**: ✓ Enabled (Strict mode)
- **Markdown support**: ✓ Enabled

## Python Standards Compliance

This environment enforces:
- **PEP 8**: Style Guide for Python Code
- **PEP 257**: Docstring Conventions
- **PEP 484**: Type Hints
- **PEP 492**: Coroutines with async/await
- **PEP 586**: Literal Type
- **Modern Python 3.12** features

## File Structure Recommendation

```
workspace/
├── .venv/                 # Virtual environment
├── .vscode/               # VS Code settings
├── src/                   # Source code
│   └── __init__.py
├── tests/                 # Test files
│   └── test_*.py
├── .gitignore            # Git ignore rules
├── .github/              # GitHub workflows (optional)
├── pyproject.toml        # Project configuration
├── requirements-dev.txt  # Development dependencies
├── ruff.toml            # Ruff configuration
└── README.md            # This file
```

## Notes

- Git is installed and configured in system PATH
- GitHub account is linked to VS Code
- Python and tools are available system-wide
- Each project should have its own `.venv` virtual environment
