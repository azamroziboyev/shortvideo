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
os.environ.setdefault("TORCH_HOME", "models")

if __name__ == "__main__":
    try:
        from app.main import main
        main()
    except ImportError as e:
        print(f"\n❌ Import Error: {e}\n")
        print("Please install all dependencies:")
        print("  pip install -r requirements.txt\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
        import traceback
        traceback.print_exc()
        sys.exit(1)
