#!/usr/bin/env python3
"""Launch Crisis-AI voice assistant from the repository root."""

import os
import sys

# Avoid UnicodeEncodeError on Windows consoles (cp1252)
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "Responses", "Src")

if SRC not in sys.path:
    sys.path.insert(0, SRC)

os.chdir(SRC)

from main_voice_assistant import main  # noqa: E402

if __name__ == "__main__":
    main()
