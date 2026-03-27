"""Command-line interface for pip-scaffold-generator."""

import argparse
import sys
from pathlib import Path

from .core import create_package


def main():
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="PEP 517/518 compliant Python package scaffold generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  scaffold-gen my-package
  scaffold-gen my-package --author "Your Name" --version 1.0.0 --description "My package"
        """,
    )
    
    parser.add_argument(
        "name",
        help="Package name (e.g., 'my-package')",
    )
    
    parser.add_argument(
        "-a", "--author",
        default=None,
        help="Author name",
    )
    
    parser.add_argument(
        "-v", "--version",
        default="0.1.0",
        help="Initial version (default: 0.1.0)",
    )
    
    parser.add_argument(
        "-d", "--description",
        default=None,
        help="Package description",
    )
    
    args = parser.parse_args()
    
    try:
        pkg_dir = create_package(
            name=args.name,
            author=args.author,
            version=args.version,
            description=args.description,
        )
        print(f"✓ Package created at: {pkg_dir}")
        print(f"\nNext steps:")
        print(f"  1. cd {args.name}")
        print(f"  2. python -m venv .venv")
        print(f"  3. .venv/Scripts/pip install -e .")
        print(f"  4. Start developing!")
        return 0
    except Exception as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
