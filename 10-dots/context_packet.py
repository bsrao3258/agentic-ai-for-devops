"""Build a small Markdown context packet from a user-provided text brief.

This is an offline teaching utility. It does not call ChatGPT, Dots, GitHub,
or any external service. Pattern-based redaction is best-effort only.
Always inspect the generated packet manually before sharing it.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# Deliberately conservative examples of common secret-like assignments.
SECRET_PATTERNS = [
    re.compile(
        r"(?i)\b(api[_-]?key|token|password|secret|client[_-]?secret)"
        r"(\s*[:=]\s*)([^\s,;]+)"
    ),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
]


def redact(text: str) -> tuple[str, int]:
    """Replace recognizable secret-like values and return replacement count."""
    total = 0
    cleaned = text

    for pattern in SECRET_PATTERNS:
        cleaned, count = pattern.subn(
            lambda match: (
                f"{match.group(1)}{match.group(2)}[REDACTED]"
                if match.lastindex and match.lastindex >= 3
                else "[REDACTED]"
            ),
            cleaned,
        )
        total += count

    return cleaned, total


def build_packet(source: Path, destination: Path) -> tuple[int, int]:
    """Create a Markdown packet and return input character and redaction counts."""
    raw = source.read_text(encoding="utf-8")
    safe_text, redaction_count = redact(raw)

    packet = (
        "# Repository Context Packet\n\n"
        "> Generated locally for review. Pattern-based redaction is not a "
        "security guarantee. Inspect before sharing.\n\n"
        "## Project brief\n\n"
        f"{safe_text.strip()}\n"
    )

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(packet, encoding="utf-8")
    return len(raw), redaction_count


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python context_packet.py <path-to-project-context.txt>")
        return 2

    source = Path(sys.argv[1])
    if not source.is_file():
        print(f"[ERROR] Input file not found: {source}")
        return 1

    destination = source.parent / "CONTEXT_PACKET.md"

    try:
        characters, redactions = build_packet(source, destination)
    except (OSError, UnicodeError) as error:
        print(f"[ERROR] Could not build context packet: {error}")
        return 1

    print(f"[OK] Context packet created: {destination.as_posix()}")
    print(f"[OK] Input characters: {characters}")
    print(f"[OK] Secret-like patterns redacted: {redactions}")
    print("Review the packet manually before sharing it.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
