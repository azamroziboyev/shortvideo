#!/usr/bin/env python3
"""Run the AI Football Shorts Editor application."""

import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

# Set environment variables
os.environ.setdefault("QT_API", "pyside6")

if __name__ == "__main__":
    try:
        from app.main import main
        main()
    except Exception as e:
        print(f"\nError: {e}\n")
        print("Please ensure all dependencies are installed:")
        print("  pip install -r requirements.txt")
        sys.exit(1)
