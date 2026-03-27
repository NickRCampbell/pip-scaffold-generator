"""Core scaffolding logic for pip-scaffold-generator."""

import shutil
import os
import re
from pathlib import Path


def create_package(name, author=None, version="0.1.0", description=None):
    """
    Create a new Python package from the template.
    
    Args:
        name: Package name (e.g., 'my-package')
        author: Author name
        version: Initial version
        description: Package description
    
    Returns:
        Path to the created package directory
    """
    # Normalize package name
    pkg_name = name.lower().replace("-", "_")
    pkg_dir = Path.cwd() / name
    
    if pkg_dir.exists():
        raise ValueError(f"Directory '{name}' already exists")
    
    # Find template
    template_dir = Path(__file__).parent.parent.parent / "_template"
    if not template_dir.exists():
        raise FileNotFoundError(f"Template directory not found at {template_dir}")
    
    # Copy template
    shutil.copytree(template_dir, pkg_dir, ignore=shutil.ignore_patterns("03-26-2026_Pip_Pkg_Scaffold_backup"))
    
    # Rename src/template_pkg to src/pkg_name
    src_template = pkg_dir / "src" / "template_pkg"
    src_new = pkg_dir / "src" / pkg_name
    if src_template.exists():
        src_template.rename(src_new)
    
    # Update test file
    test_file = pkg_dir / "tests" / "test_template_pkg.py"
    test_new = pkg_dir / "tests" / f"test_{pkg_name}.py"
    if test_file.exists():
        test_file.rename(test_new)
        _update_file_content(test_new, "template_pkg", pkg_name)
    
    # Update pyproject.toml
    pyproject_file = pkg_dir / "pyproject.toml"
    _update_pyproject(pyproject_file, name, pkg_name, author, version, description)
    
    # Update __init__.py
    init_file = src_new / "__init__.py"
    if init_file.exists():
        init_file.write_text(f'"""Package {pkg_name}."""\n\n__version__ = "{version}"\n')
    
    return pkg_dir


def _update_file_content(filepath, old_text, new_text):
    """Replace text in a file."""
    with open(filepath, 'r') as f:
        content = f.read()
    
    content = content.replace(old_text, new_text)
    
    with open(filepath, 'w') as f:
        f.write(content)


def _update_pyproject(filepath, pkg_name, module_name, author, version, description):
    """Update pyproject.toml with package metadata."""
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Update name
    content = re.sub(r'name = "template-pkg"', f'name = "{pkg_name}"', content)
    
    # Update version
    content = re.sub(r'version = "0\.1\.0"', f'version = "{version}"', content)
    
    # Update description
    if description:
        content = re.sub(r'description = ".*?"', f'description = "{description}"', content)
    
    # Update author
    if author:
        content = re.sub(r'authors = \[\{name = ".*?"\}\]', f'authors = [{{name = "{author}"}}]', content)
    
    # Update package path
    content = re.sub(r'packages = find:\(\)\s*where = \["src/template_pkg"\]', 
                    f'where = ["src/{module_name}"]', content)
    
    with open(filepath, 'w') as f:
        f.write(content)
