#!/usr/bin/env python3
"""Entry generator for Your Pillow's Funniest One-Line Complaint About You."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import sys

MAX_LENGTH = 160
DEFAULT_ENTRY_PATH = Path("/output/entry.txt")

FINAL_COMPLAINT = (
    "You drooled through my seam at 2:43 AM, flipped me 17 times, "
    "and punched me for being damp\u2014I'm divorcing you and taking "
    "sole custody of the cool side."
)


@dataclass(frozen=True)
class EntryWriter:
    text: str
    destination: Path

    def sanitized(self) -> str:
        candidate = self.text
        if not candidate or candidate.isspace():
            raise ValueError("Entry cannot be empty or whitespace only.")
        if "\n" in candidate or "\r" in candidate:
            raise ValueError("Entry must be a single line with no newlines.")
        if len(candidate) > MAX_LENGTH:
            raise ValueError(
                f"Entry must be at most {MAX_LENGTH} characters (got {len(candidate)})."
            )
        if candidate.count(".") != 1 or not candidate.endswith("."):
            raise ValueError("Entry must be exactly one sentence ending with a period.")
        return candidate

    def write(self) -> Path:
        payload = self.sanitized()
        self.destination.parent.mkdir(parents=True, exist_ok=True)
        with self.destination.open("w", encoding="utf-8", newline="") as handle:
            handle.write(payload)
        return self.destination


def resolve_output_path(args: list[str]) -> Path:
    return Path(args[0]) if args else DEFAULT_ENTRY_PATH


def run(args: list[str] | None = None) -> int:
    cli_args = sys.argv[1:] if args is None else args
    writer = EntryWriter(text=FINAL_COMPLAINT, destination=resolve_output_path(cli_args))
    writer.write()
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
