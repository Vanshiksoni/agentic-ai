import os
import sys
import io
from pathlib import Path

# Force UTF-8 encoding on Windows standard streams to prevent charmap crashes with emojis
if sys.platform.startswith("win"):
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

# Add project root directory to the python path to ensure robust imports
project_root = Path(__file__).resolve().parent
sys.path.insert(0, str(project_root))

from src.project_assistant.main import main

if __name__ == "__main__":
    main()
