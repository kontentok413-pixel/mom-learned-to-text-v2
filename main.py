"""Mom Just Learned to Text: The One-Liner (v2).

Writes a single-line mom text entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(default: /output) and validates the hard gate (UTF-8, single line, 1-120 chars).

Joke design:
- Mechanism: Typing-dots confusion paired with parental stakes inversion.
- Authentic mom voice: Leads with "Honey" and describes the live typing
  indicator innocently ("those three little dots won't stop bouncing") without
  knowing the term "typing indicator," then immediately assumes the worst.
- Where the turn is: The sudden leap from unexplained typing suspense straight
  to peak maternal dread ("Are you in the hospital") immediately treated as
  equal in severity to a sacred household loss ("my good Tupperware?").
- Why it beats the old all-caps line: Caps-lock confusion ("sorry for yelling")
  is one of the most saturated angles in a 4,021-entry pool, and the old line
  stacked two generic clichés without a real twist. Typing-dots suspense is far
  fresher, reads as one unified comedic arc, and lands sharply on the final word.
"""

from pathlib import Path
import os
import sys

ENTRY = (
    "Honey those three little dots won't stop bouncing. "
    "Are you in the hospital or did you lose my good Tupperware?"
)

MIN_CHARS = 1
MAX_CHARS = 120


def validate_entry(text: str) -> None:
    if not isinstance(text, str):
        raise ValueError(f"Entry must be a string, got {type(text).__name__}.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline characters.")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"Entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}."
        )
    text.encode("utf-8")


def main() -> int:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(1)
