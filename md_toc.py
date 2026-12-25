#!/usr/bin/env python3
"""md-toc: generate a table of contents for a Markdown file."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
FENCE_RE = re.compile(r"^\s*(```|~~~)")


def slugify(text: str) -> str:
    """Return a GitHub-style anchor slug for a heading."""
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"\s+", "-", text)
    return text


def extract_headings(markdown: str) -> list[tuple[int, str]]:
    """Return (level, title) pairs for ATX headings outside code fences."""
    headings: list[tuple[int, str]] = []
    in_fence = False
    for line in markdown.splitlines():
        if FENCE_RE.match(line):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        match = HEADING_RE.match(line)
        if match:
            headings.append((len(match.group(1)), match.group(2).strip()))
    return headings


def build_toc(markdown: str, max_level: int = 3) -> str:
    """Build a nested Markdown table of contents."""
    headings = [
        (level, title)
        for level, title in extract_headings(markdown)
        if level <= max_level
    ]
    if not headings:
        return ""

    top_level = min(level for level, _ in headings)
    used: dict[str, int] = {}
    lines: list[str] = []
    for level, title in headings:
        base = slugify(title)
        count = used.get(base, 0)
        used[base] = count + 1
        anchor = base if count == 0 else f"{base}-{count}"
        indent = "  " * (level - top_level)
        lines.append(f"{indent}- [{title}](#{anchor})")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a table of contents for a Markdown file."
    )
    parser.add_argument("file", help="path to the Markdown file ('-' for stdin)")
    parser.add_argument(
        "--max-level",
        type=int,
        default=3,
        choices=range(1, 7),
        metavar="{1..6}",
        help="deepest heading level to include (default: 3)",
    )
    parser.add_argument(
        "-o", "--output", help="write the TOC to this file instead of stdout"
    )
    args = parser.parse_args(argv)

    if args.file == "-":
        markdown = sys.stdin.read()
    else:
        markdown = Path(args.file).read_text(encoding="utf-8")

    toc = build_toc(markdown, max_level=args.max_level)
    if not toc:
        print("No headings found.", file=sys.stderr)
        return 1

    if args.output:
        Path(args.output).write_text(toc + "\n", encoding="utf-8")
    else:
        print(toc)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
