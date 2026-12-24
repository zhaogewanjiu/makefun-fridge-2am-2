#!/usr/bin/env python3
"""The 2 AM Fridge Excuse - make.fun entry."""

from pathlib import Path

LINE = "I ate nothing. Your 1:47 AM just-looking trips ate everything."


def main() -> None:
    # Self-check: <15 words and <=100 characters.
    words = LINE.split()
    assert len(words) < 15, f"too many words: {len(words)}"
    assert len(LINE) <= 100, f"too long: {len(LINE)}"

    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable outside the sandbox.
        output_path = Path("output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(LINE + "\n", encoding="utf-8")

    written = output_path.read_text(encoding="utf-8").strip()
    assert written == LINE, "written entry does not match LINE"

    print(LINE)
    print(f"self-check ok: chars={len(LINE)}/100 words={len(words)} output={output_path}")


if __name__ == "__main__":
    main()
