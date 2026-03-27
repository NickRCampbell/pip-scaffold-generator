# 🚀 Quick Start: Create New Python Packages

This workspace is configured to instantly create and set up new Python packages following all PEP standards. Choose your preferred method below.

## Method 1: VS Code Task (Easiest)

### Step 1: Open Command Palette
Press `Ctrl+Shift+P` and search for "Run Task"

### Step 2: Select "Create New Python Package"
Click on "Create New Python Package" from the dropdown

### Step 3: Enter Package Details
You'll be prompted for:
- **Package name**: e.g., `my-package` (will be converted to `my_package` for Python imports)
- **Description**: Short description of what your package does
- **Author name**: Your full name
- **Email**: Your email address

### Step 4: Wait for Setup
The script will:
✓ Copy template files  
✓ Customize all configuration files  
✓ Create virtual environment  
✓ Install dev dependencies  
✓ Initialize git repository  

### Step 5: Start Coding
1. `cd my-package` (your new package directory)
2. Open the project in VS Code
3. Start editing in `src/my_package/`

---

## Method 2: Command Line

### Using the Script Directly

```powershell
# Navigate to the playground directory
cd C:\Users\admin\Documents\3D_Printer_Data\VS_Code_GPT_Playground

# Run the script with your package details
.\new-package.ps1 -PackageName "my-package" `
                   -Description "My awesome package" `
                   -Author "John Doe" `
                   -Email "john@example.com" `
                   -OutputDir "C:\path\to\projects"
```

### Arguments

| Argument | Required | Example | Notes |
|----------|----------|---------|-------|
| `-PackageName` | Yes | `my-package` | Use hyphens or underscores |
| `-Description` | Yes | `My awesome package` | Short description |
| `-Author` | Yes | `John Doe` | Your full name |
| `-Email` | Yes | `john@example.com` | Your email |
| `-OutputDir` | No | `C:\projects` | Default: current directory |

### Example

```powershell
.\new-package.ps1 -PackageName "data-processor" `
                   -Description "Process and analyze data files" `
                   -Author "Jane Smith" `
                   -Email "jane@example.com"
```

This creates: `C:\...\..\data-processor/`

---

## What Gets Created

### Directory Structure
```
my-package/
├── src/
│   └── my_package/              # Your package code
│       ├── __init__.py
│       └── (add your modules here)
├── tests/
│   ├── __init__.py
│   └── test_example.py          # Example test
├── docs/
│   └── source/                  # Documentation source
├── changelog/
│   └── (keep changelog entries here)
├── .vscode/
│   └── settings.json            # VS Code configuration
├── .venv/                       # Virtual environment (activated)
├── .gitignore                   # Git ignore rules
├── pyproject.toml               # PEP 621 project config
├── ruff.toml                    # Ruff linter config
├── README.md                    # Project README
├── CONTRIBUTING.md              # Contribution guidelines
├── LICENSE                      # MIT License
├── QUICKSTART.md               # Quick start guide
└── (git initialized)
```

### Installed Tools

**Linting & Formatting:**
- Ruff (PEP 8 compliance)
- Black (code formatting)
- MyPy (type checking)

**Testing:**
- pytest (testing framework)
- pytest-cov (coverage reporting)

**Build & Packaging:**
- setuptools
- wheel
- build

---

## Next Steps After Creation

### 1. Activate Virtual Environment
```powershell
cd my-package
.\.venv\Scripts\Activate.ps1
```

### 2. Install Package in Development Mode
```powershell
pip install -e ".[dev]"
```

The `[dev]` extras install:
- ruff, black, mypy (linting/formatting)
- pytest, pytest-cov (testing)
- tox (multi-environment testing)

### 3. Start Developing
- Edit files in `src/my_package/`
- Add tests in `tests/test_*.py`
- VS Code auto-formats on save

### 4. Common Commands

```powershell
# Run tests
pytest

# Run tests with coverage report
pytest --cov

# Format code
ruff format src/

# Lint code
ruff check src/

# Type check
mypy src/

# View coverage in browser
pytest --cov-report=html
start htmlcov\index.html
```

---

## PEP Standards Compliance

Your new package is automatically configured for:

| PEP | Standard | Status |
|-----|----------|--------|
| **PEP 8** | Style Guide | ✓ Enforced by Ruff |
| **PEP 257** | Docstrings | ✓ Enforced by Ruff |
| **PEP 440** | Version Identifiers | ✓ setuptools-scm |
| **PEP 484** | Type Hints | ✓ MyPy strict mode |
| **PEP 517** | Build System | ✓ setuptools backend |
| **PEP 518** | Build Requirements | ✓ pyproject.toml |
| **PEP 621** | Project Metadata | ✓ pyproject.toml |
| **PEP 427** | Wheel Format | ✓ Available |

---

## Publishing Your Package

### Build Distribution
```powershell
python -m build
```
Creates: `dist/my_package-0.1.0.tar.gz` and `.whl`

### Upload to PyPI
```powershell
pip install twine
twine upload dist/*
```

### Tag Release (automatic versioning)
```powershell
git tag v1.0.0
git push --tags
python -m build
twine upload dist/*
```

---

## Customization

### Change Package Metadata
Edit `pyproject.toml`:
- Package name, version, description
- Author, license
- Dependencies, optional dependencies
- URLs (homepage, docs, repository)

### Change Linting Rules
Edit `pyproject.toml` `[tool.ruff.lint]` section:
```toml
[tool.ruff.lint]
select = ["E", "W", "F", ...]  # Rules to enforce
ignore = ["E501"]               # Rules to ignore
```

### Change Line Length
Edit `pyproject.toml`:
```toml
[tool.ruff]
line-length = 100

[tool.black]
line-length = 100
```

### Change Python Version
Edit `pyproject.toml`:
```toml
[project]
requires-python = ">=3.12"

[tool.ruff]
target-version = "py312"
```

---

## Troubleshooting

### Virtual Environment Not Activating
```powershell
# Set execution policy if needed
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try again
.\.venv\Scripts\Activate.ps1
```

### Git Not Found
Install Git: https://git-scm.com/download/win

Then re-run the script.

### Permission Denied on Script
```powershell
# Make script executable
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Python Not Found
Make sure Python 3.12+ is installed and in PATH:
```powershell
python --version
```

---

## Advanced Usage

### Create Package Without Virtual Environment
```powershell
# Modify the script or run git/file operations manually
```

### Use Different Python Version
Edit `new-package.ps1` and change:
```powershell
& "C:\Program Files\Python312\python.exe" ...
# to your Python path
```

### Custom Template
Modify files in `_template/` directory to change defaults.

---

## Support

For issues or questions:
1. Check [PACKAGE_DEVELOPMENT.md](PACKAGE_DEVELOPMENT.md) for detailed guide
2. Read PEP standards: https://peps.python.org/
3. Check tool documentation:
   - Ruff: https://docs.astral.sh/ruff/
   - pytest: https://docs.pytest.org/
   - setuptools: https://setuptools.pypa.io/
   - MyPy: https://www.mypy-lang.org/

---

## Summary

### Create Package in 3 Steps:

1. **In VS Code**: `Ctrl+Shift+P` → "Run Task" → "Create New Python Package"
2. **Enter details** when prompted
3. **Start coding** in the new package directory

That's it! You have a fully-configured, PEP-compliant Python package ready to develop.
