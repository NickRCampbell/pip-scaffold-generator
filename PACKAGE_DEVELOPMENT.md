# Python Package Development Guide

This workspace is fully configured for professional Python package development following all latest PEP standards.

## Quick Start: Creating a Package

### 1. Project Structure
```
my-package/
├── src/
│   └── my_package/
│       ├── __init__.py
│       └── main.py
├── tests/
│   ├── __init__.py
│   └── test_main.py
├── docs/
│   └── source/
├── changelog/
│   └── .gitkeep
├── pyproject.toml
├── README.md
└── CONTRIBUTING.md
```

### 2. Update pyproject.toml
Replace metadata in the root `pyproject.toml`:
```toml
[project]
name = "my-package"
description = "Your package description"
authors = [{name = "Your Name", email = "you@example.com"}]
```

### 3. Activate Virtual Environment
```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Develop and Test
```powershell
# Install in editable mode with dev dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Run linting
ruff check src/
ruff format src/

# Type checking
mypy src/

# Coverage report
pytest --cov-report=html
```

## PEP Standards Compliance

### Build System (PEP 517/518)
- **PEP 517**: Specifies build backend interface
- **PEP 518**: Specifies build system requirements in `pyproject.toml`
- **Status**: ✓ Configured with setuptools + wheel

### Project Metadata (PEP 621)
- Replaces `setup.py` and `setup.cfg`
- All metadata in `pyproject.toml`
- **Status**: ✓ Full compliance

### Version Management (PEP 440)
- Semantic versioning format
- Configured with `setuptools-scm` for automatic git-based versioning
- Format: `major.minor.patch[.devN|aN|bN|rcN]`
- **Status**: ✓ tags like `v1.0.0` auto-increment versions

### Wheel Binary Format (PEP 427)
- Universal wheel support
- **Status**: ✓ Available via `build` tool

### Import Hooks (PEP 451/517)
- **Status**: ✓ Configured for namespace packages

### Type Hints (PEP 484/586/645)
- Function annotations
- Class annotations
- Literal types
- **Status**: ✓ MyPy strict mode enabled

### Code Style (PEP 8 / PEP 257)
- Line length: 100 characters (configurable)
- Docstrings: PEP 257 format
- **Status**: ✓ Enforced by Ruff + Black

## Package Building & Distribution

### Build Package
```powershell
# Install build tool
pip install build

# Create wheel and sdist
python -m build

# Output: dist/my_package-0.1.0.tar.gz and dist/my_package-0.1.0-py3-none-any.whl
```

### Publish to PyPI
```powershell
# Install twine
pip install twine

# Upload to PyPI (requires credentials)
twine upload dist/*

# Or TestPyPI first
twine upload --repository testpypi dist/*
```

## Tools Installed

### Linting & Formatting
| Tool | Purpose | PEP |
|------|---------|-----|
| **Ruff** | Fast Python linter | PEP 8 |
| **Black** | Code formatter | PEP 8 |
| **isort** | Import sorting | PEP 8 |
| **MyPy** | Type checking | PEP 484 |
| **PyLint** | Static analysis | - |
| **Bandit** | Security linting | - |

### Build & Publishing
| Tool | Purpose | PEP |
|------|---------|-----|
| **build** | Build backend | PEP 517 |
| **setuptools** | Package distribution | PEP 517/660 |
| **setuptools-scm** | Version from git | PEP 440 |
| **wheel** | Binary packaging | PEP 427 |
| **twine** | PyPI upload | - |
| **flit** | Simple packaging | PEP 517 |

### Testing & Quality
| Tool | Purpose | PEP |
|------|---------|-----|
| **pytest** | Testing framework | PEP 441 |
| **coverage** | Test coverage | PEP 441 |
| **tox** | Multi-environment testing | - |
| **towncrier** | Changelog generation | - |

### Documentation
| Tool | Purpose | PEP |
|------|---------|-----|
| **Sphinx** | Documentation generator | PEP 257 |
| **sphinx-rtd-theme** | ReadTheDocs theme | - |

## VS Code Configuration

### Extensions Installed
- **Python** (ms-python.python) - Python language support
- **Pylance** (ms-python.vscode-pylance) - Advanced language server
- **Ruff** (charliermarsh.ruff) - Ruff integration
- **isort** (ms-python.isort) - Import sorting
- **Code Spell Checker** (streetsidesoftware.code-spell-checker)
- **Markdown All in One** (yzhang.markdown-all-in-one)

### Settings Applied
- **Formatter**: Ruff with Black style
- **Line Length**: 100 characters
- **Auto-format on Save**: Enabled
- **Type Checking Mode**: Strict (MyPy)
- **Spell Checking**: Enabled for Python/Markdown/JSON/YAML

### Keyboard Shortcuts
```
Format document:     Shift+Alt+F
Organize imports:    Ruff auto-fixes on save
Run linter:          Ruff runs on save
Type check:          MyPy runs on workspace
```

## Common Workflows

### Create New Package
```powershell
cd C:\Users\admin\Documents\3D_Printer_Data\VS_Code_GPT_Playground
mkdir my-package
cd my-package

# Copy configuration files from playground
copy ..\pyproject.toml .
copy ..\ruff.toml .
copy ..\requirements-dev.txt .
copy ..\.gitignore .

# Create structure
mkdir src\my_package
mkdir tests
mkdir docs\source

# Create __init__.py files
"" | Out-File src\my_package\__init__.py
"" | Out-File tests\__init__.py

# Initialize git
git init

# Create virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

### Development Cycle
```powershell
# 1. Write code in src/
# 2. VS Code auto-formats and lints on save

# 3. Run tests
pytest

# 4. Check coverage
pytest --cov-report=html
# Open htmlcov/index.html in browser

# 5. Type check
mypy src/

# 6. Add changelog entry (optional)
# Create file: changelog/<issue_number>.<type>.rst
# Types: feature, bugfix, doc, removal

# 7. Commit with conventional commits
# git commit -m "feat: add new feature"

# 8. Tag release (setuptools-scm uses git tags)
git tag v1.0.0
git push --tags

# 9. Build
python -m build

# 10. Upload
twine upload dist/*
```

### Running Tests Across Python Versions
```powershell
# Install tox
pip install tox

# Create tox.ini or use pyproject.toml

# Run tests on multiple Python versions
tox
```

## Configuration Files

### `pyproject.toml`
- Build system specification (PEP 517/518)
- Project metadata (PEP 621)
- Tool configurations (ruff, black, mypy, pytest, coverage)
- All following latest PEP standards

### `ruff.toml`
- Ruff-specific linting rules
- Line length: 100
- Comprehensive rule selection

### `.vscode/settings.json`
- Python formatter: Ruff
- Type checking: MyPy strict mode
- Auto-format on save
- Spellcheck enabled

### `requirements-dev.txt`
- All development dependencies
- Includes PEP 517/518/621/440 compliant tools

## Next Steps

1. **Create your first package** - Follow "Create New Package" workflow
2. **Read PEP 621** - https://peps.python.org/pep-0621/
3. **Setup GitHub Actions** - Automate testing/linting/publishing
4. **Create ReadTheDocs** - Auto-generate documentation
5. **Configure pre-commit** - Automatically lint before commits

## Resources

- **PEP Index**: https://peps.python.org/
- **Packaging Guide**: https://packaging.python.org/
- **PyPI**: https://pypi.org/
- **Ruff**: https://docs.astral.sh/ruff/
- **pytest**: https://docs.pytest.org/
- **setuptools**: https://setuptools.pypa.io/

## Status Check

Run this to verify everything is set up:
```powershell
# Check all tools are installed
ruff --version
black --version
mypy --version
pytest --version
twine --version
build --version

# Check virtual environment
ls .venv\Scripts

# Check Python version
python --version

# Verify pyproject.toml
python -m build --help
```
