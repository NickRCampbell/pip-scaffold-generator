# 🐍 Professional Python Package Development Environment

Complete, automated setup for creating PEP-compliant Python packages instantly.

## What's Included

### ✨ Automatic Project Scaffolding
- **One-command package creation** with full structure
- **Virtual environment** auto-setup with `.venv`
- **Complete configuration** - pyproject.toml, ruff.toml, .gitignore, etc.
- **Development tools** - linting, formatting, testing, type checking
- **Git initialization** - ready to commit

### 🛠️ Development Tools (All Installed)

| Category | Tools | Purpose |
|----------|-------|---------|
| **Linting** | Ruff, PyLint | PEP 8 enforcement |
| **Formatting** | Black, Ruff, isort | Code style consistency |
| **Type Checking** | MyPy | Python type hints validation |
| **Testing** | pytest, pytest-cov | Testing framework + coverage |
| **Building** | build, setuptools, wheel | Package creation |
| **Publishing** | twine | PyPI upload |
| **Versioning** | setuptools-scm | Git-based versioning |
| **Multi-env** | tox | Test multiple Python versions |
| **Changelog** | towncrier | Automated CHANGELOG generation |

### 📋 PEP Standards (100% Compliance)
- **PEP 8** - Style Guide
- **PEP 257** - Docstring Conventions  
- **PEP 440** - Version Identification
- **PEP 484** - Type Hints
- **PEP 517/518** - Build System
- **PEP 621** - Project Metadata
- **PEP 427** - Wheel Binary Package

### 🎯 VS Code Integration
- **Auto-format on save** (Ruff/Black)
- **Type checking** (MyPy strict mode)
- **Spell checking** (codebase + docs)
- **Extension ready** (Ruff, Python, Pylance, isort)

### 📦 What Gets Installed System-Wide

| Component | Version | Status |
|-----------|---------|--------|
| **Git** | 2.43.0 | ✓ System PATH |
| **Python** | 3.12.1 | ✓ System PATH |
| **Python Scripts** | Latest | ✓ Scripts in PATH |

---

## 🚀 Quick Start: Create Your First Package

### Option 1: VS Code (Recommended - Easiest)

1. **Open Command Palette**: `Ctrl+Shift+P`
2. **Search**: "Run Task"
3. **Select**: "Create New Python Package"
4. **Fill in**:
   - Package name: `my-package`
   - Description: `My awesome package`
   - Author: Your name
   - Email: Your email
5. **Done!** Project created with everything configured

### Option 2: PowerShell Command Line

```powershell
cd C:\Users\admin\Documents\3D_Printer_Data\VS_Code_GPT_Playground
.\new-package.ps1 `
  -PackageName "my-package" `
  -Description "My awesome package" `
  -Author "John Doe" `
  -Email "john@example.com"
```

### Option 3: Terminal in New Directory

```powershell
# Navigate to where you want projects
cd D:\projects

# Run the scaffolding script
powershell C:\Users\admin\Documents\3D_Printer_Data\VS_Code_GPT_Playground\new-package.ps1 `
  -PackageName "my-package" `
  -Description "My awesome package" `
  -Author "John Doe" `
  -Email "john@example.com" `
  -OutputDir "."
```

---

## 📁 What Gets Created

Every new package includes:

```
my-package/
├── .venv/                      # Virtual environment (activated)
├── src/
│   └── my_package/            # Your package code
│       └── __init__.py
├── tests/
│   ├── __init__.py
│   └── test_example.py        # Example test (editable)
├── docs/
│   └── source/               # Documentation source
├── changelog/                # Changelog entries (towncrier)
├── .vscode/
│   └── settings.json        # VS Code configuration
├── .gitignore              # Git ignore rules
├── pyproject.toml          # PEP 621 project metadata
├── README.md               # Project documentation
├── CONTRIBUTING.md         # Contribution guidelines
├── LICENSE                 # MIT License
├── QUICKSTART.md           # Quick start guide
└── .git/                   # Git repository initialized
```

---

## 🎯 Next Steps After Creation

### 1. Navigate to Your Project
```powershell
cd my-package
```

### 2. Activate Virtual Environment
```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Package in Dev Mode
```powershell
pip install -e ".[dev]"
```

### 4. Start Coding
- Edit files in `src/my_package/`
- Add tests in `tests/test_*.py`
- VS Code auto-formats on save ✨

### 5. Common Development Commands

```powershell
# Run tests
pytest

# Run tests with coverage
pytest --cov

# Format code
ruff format src/

# Check code style
ruff check src/

# Type check
mypy src/

# View coverage report
pytest --cov-report=html
start htmlcov\index.html
```

---

## 📚 File Explanations

### pyproject.toml
Modern Python project configuration (PEP 621). Contains:
- Package metadata (name, version, description, author, etc.)
- Dependencies and optional dependencies
- Tool configurations (ruff, black, mypy, pytest, coverage)
- Build system specification (PEP 517/518)

### ruff.toml
Since Ruff is the primary linter/formatter:
- Linting rules (E, W, F, I, etc. - all PEP standards)
- Formatting options
- Line length settings

### .vscode/settings.json
VS Code configuration:
- Python interpreter (local .venv)
- Formatter: Ruff
- Auto-format on save
- Type checking: MyPy strict mode
- Spell checking enabled

### pyproject.toml [tool.*] Sections
- `[tool.ruff]` - Linter/formatter config
- `[tool.black]` - Black formatter config
- `[tool.mypy]` - Type checker config  
- `[tool.pytest.ini_options]` - Test framework config
- `[tool.coverage.run]` - Coverage config
- `[tool.setuptools-scm]` - Version from git tags

---

## 🔄 Workflow Example

### Step 1: Create Package
```powershell
# In VS Code: Ctrl+Shift+P → Run Task → Create New Python Package
# Or command line:
.\new-package.ps1 -PackageName "data-processor" -Description "Process CSV files" -Author "Jane" -Email "jane@example.com"
```

### Step 2: Start Developing
```powershell
cd data-processor
.\.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
code .  # Open in VS Code
```

### Step 3: Write Code
```python
# src/data_processor/__init__.py
"""Data processor module."""

def process_data(filename: str) -> list[str]:
    """Process data from CSV file.
    
    Args:
        filename: Path to CSV file
        
    Returns:
        Processed data rows
    """
    # Your implementation here
    return []
```

### Step 4: Write Tests
```python
# tests/test_processor.py
import pytest
from data_processor import process_data

def test_process_data():
    result = process_data("test.csv")
    assert isinstance(result, list)
```

### Step 5: Format and Lint (Auto on Save)
```powershell
# VS Code does this automatically!
# Or manually:
ruff format src/
ruff check src/
mypy src/
```

### Step 6: Run Tests
```powershell
pytest
pytest --cov  # With coverage
```

### Step 7: Commit to Git
```powershell
git add .
git commit -m "feat: add data processing"
```

### Step 8: Publish Package
```powershell
git tag v1.0.0
python -m build
twine upload dist/*
```

---

## 🎨 Customization

### Change Package Metadata
Edit `pyproject.toml`:
```toml
[project]
name = "my-package"
description = "My package description"
authors = [{name = "Your Name", email = "your@email.com"}]
```

### Change Linting Rules
Edit `pyproject.toml`:
```toml
[tool.ruff.lint]
select = ["E", "W", "F", ...]  # Rules to enable
ignore = ["E501"]               # Rules to disable
```

### Change Python Version
Edit `pyproject.toml`:
```toml
[project]
requires-python = ">=3.12"

[tool.mypy]
python_version = "3.12"
```

### Change Line Length
Edit `pyproject.toml`:
```toml
[tool.ruff]
line-length = 88  # or 100, 120, etc.

[tool.black]
line-length = 88
```

---

## 📖 Documentation

### In Your Project
- **QUICKSTART.md** - Quick start guide
- **README.md** - Project documentation
- **CONTRIBUTING.md** - Contribution guidelines

### In Playground
- **SETUP.md** - Initial workspace setup
- **PACKAGE_DEVELOPMENT.md** - Detailed package dev guide
- **QUICKSTART_SCAFFOLD.md** - Scaffolding system guide (this)

### External Resources
- [PEP 8 - Style Guide](https://peps.python.org/pep-0008/)
- [Ruff Documentation](https://docs.astral.sh/ruff/)
- [pytest Documentation](https://docs.pytest.org/)
- [MyPy Documentation](https://www.mypy-lang.org/)
- [Python Packaging Guide](https://packaging.python.org/)

---

## ⚠️ Troubleshooting

### PowerShell Execution Policy Error
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Virtual Environment Not Activating
```powershell
# Try with full path
& "C:\Users\admin\Documents\3D_Printer_Data\VS_Code_GPT_Playground\test-pkg\.venv\Scripts\Activate.ps1"
```

### Git Not Found
- Install Git: https://git-scm.com/download/win
- Or disable git init in the script

### Import Errors in VS Code
- Ensure `.venv` is selected as Python interpreter
- Run `pip install -e ".[dev]"`  in the virtual environment

### Ruff Configuration Errors
- Check `pyproject.toml` for syntax errors
- Verify line-length is only in `[tool.ruff]` section

---

## 🚦 Status Checklist

Verify everything is working:

```powershell
# Check tools
git --version                    # Should show git version
python --version               # Should show Python 3.12.1
ruff --version                 # Should show ruff version
black --version                # Should show black version

# Create test package
.\new-package.ps1 -PackageName "test" -Description "Test" -Author "You" -Email "you@example.com"

# Verify project structure
cd test
ls -Recurse | Select-Object -First 20

# Check virtual environment
.\.venv\Scripts\Activate.ps1
python -c "import sys; print(sys.prefix)"

# Run example test
pytest tests/
```

---

## 📝 How It Works

### new-package.ps1 Script Does:

1. **Normalize** package name (hyphens ↔ underscores)
2. **Copy** template from `_template/` directory
3. **Replace** tokens:
   - `{PACKAGE_NAME}` → your_package
   - `{PACKAGE_DESCRIPTION}` → Your description
   - `{AUTHOR_NAME}` → Your name
   - `{AUTHOR_EMAIL}` → Your email
4. **Create** virtual environment
5. **Install** dev dependencies (ruff, black, mypy, pytest, etc.)
6. **Initialize** git repository
7. **Display** Quick start instructions

### Files Involved:

| File | Purpose |
|------|---------|
| `_template/` | Template directory for new projects |
| `new-package.ps1` | Main scaffolding script |
| `.vscode/tasks.json` | VS Code task definition |
| `QUICKSTART_SCAFFOLD.md` | This guide |

---

## 🎓 Learning Path

1. **Create first package** - Use VS Code task or new-package.ps1
2. **Read QUICKSTART.md** - In your new project
3. **Write simple module** - src/my_package/main.py
4. **Write tests** - tests/test_main.py
5. **Run pytest** - See tests pass
6. **Check linting** - ruff check src/
7. **Read PACKAGE_DEVELOPMENT.md** - Full workflow guide
8. **Publish package** - Push to GitHub, then PyPI

---

## 🆘 Getting Help

### If Something Doesn't Work

1. Check the error message
2. Search in relevant documentation:
   - Ruff docs: https://docs.astral.sh/ruff/
   - Python packaging: https://packaging.python.org/
   - pytest docs: https://docs.pytest.org/
3. Verify installation: `python -m pip list`
4. Check Python version: `python --version`
5. Verify Git: `git --version`

### Common Issues

| Issue | Solution |
|-------|----------|
| `powershell: File cannot be loaded` | Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` |
| `python: command not found` | Reinstall Python 3.12+ with PATH option checked |
| `ruff: command not found` | Run `pip install ruff` in active venv |
| `git: command not found` | Install Git: https://git-scm.com/download/win |

---

## 🎉 Summary

You now have:

✅ **Git** - Version control system  
✅ **Python 3.12** - Latest Python version  
✅ **Complete dev environment** - All tools installed  
✅ **Project template** - Ready to use _template/ directory  
✅ **Automation script** - new-package.ps1  
✅ **VS Code integration** - Tasks for one-click project creation  
✅ **PEP compliance** - All standards enforced  

### To Create a Package:
1. Run VS Code Task: `Ctrl+Shift+P` → "Create New Python Package"
2. Fill in your package details
3. Start coding!

**That's it! You're ready to build professional Python packages.**
