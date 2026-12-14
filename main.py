#!/usr/bin/env python3
"""Life With AI Assistants: write one funny line about daily life with AI."""

import os
from pathlib import Path

ENTRY = (
    "My AI assistant has read my diary, my drafts, and my search "
    "history, and still opens with 'Great question!'"
)


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert "  " not in line, "entry must not contain double spaces"
    assert 1 <= len(line) <= 140, f"entry must be 1-140 characters, got {len(line)}"
    assert "AI assistant" in line, "entry must be about life with an AI assistant"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line, encoding="utf-8")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
