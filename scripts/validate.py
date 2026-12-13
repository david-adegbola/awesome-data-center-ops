#!/usr/bin/env python3
"""Validate README.md formatting, alphabetical ordering, TOC anchors, and duplicates."""

from __future__ import annotations

import re
import sys
from pathlib import Path

README_PATH = Path(__file__).resolve().parent.parent / "readme.md"

ENTRY_RE = re.compile(r"^- \[([^\]]+)\]\((https?://[^)\s]+)\) - (.+)$")
HEADING_RE = re.compile(r"^(#{2,3})\s+(.+)$")
TOC_LINK_RE = re.compile(r"^\s*- \[([^\]]+)\]\(#([^)]+)\)$")
TRACKING_RE = re.compile(r"[?&](utm_|ref=|fbclid=|gclid=)", re.IGNORECASE)


def slugify(heading: str) -> str:
    """Convert a Markdown heading into a GitHub-style anchor slug."""
    slug = heading.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    return slug.replace(" ", "-")


def validate(readme_path: Path) -> list[str]:
    errors: list[str] = []
    lines = readme_path.read_text(encoding="utf-8").splitlines()

    headings: set[str] = set()
    toc_anchors: list[tuple[int, str]] = []
    seen_urls: dict[str, int] = {}

    in_toc = False
    current_section = ""
    section_entries: list[tuple[int, str]] = []

    def flush_section() -> None:
        nonlocal section_entries
        if len(section_entries) > 1:
            names = [name for _, name in section_entries]
            expected = sorted(names, key=lambda s: s.casefold())
            if names != expected:
                for (lineno, actual), exp in zip(section_entries, expected):
                    if actual != exp:
                        errors.append(
                            f"Line {lineno}: Section '{current_section}' is not sorted "
                            f"alphabetically (found '{actual}', expected '{exp}')."
                        )
                        break
        section_entries = []

    for lineno, line in enumerate(lines, start=1):
        heading_match = HEADING_RE.match(line)
        if heading_match:
            flush_section()
            title = heading_match.group(2).strip()
            headings.add(slugify(title))
            in_toc = title.lower() == "contents"
            current_section = title
            continue

        if in_toc:
            toc_match = TOC_LINK_RE.match(line)
            if toc_match:
                toc_anchors.append((lineno, toc_match.group(2)))
            continue

        if line.startswith("- [") and current_section not in {"Contents", "Contributing", "License"}:
            entry_match = ENTRY_RE.match(line)
            if not entry_match:
                errors.append(
                    f"Line {lineno}: Entry does not match '- [Name](https://...) - Description.' format."
                )
                continue

            name, url, desc = entry_match.groups()
            section_entries.append((lineno, name))

            if not url.startswith("https://"):
                errors.append(f"Line {lineno}: Prefer HTTPS URL for '{name}' ({url}).")

            if TRACKING_RE.search(url):
                errors.append(f"Line {lineno}: Remove tracking query params from URL ({url}).")

            normalized_url = url.rstrip("/").lower()
            if normalized_url in seen_urls:
                errors.append(
                    f"Line {lineno}: Duplicate URL '{url}' (first seen on line {seen_urls[normalized_url]})."
                )
            else:
                seen_urls[normalized_url] = lineno

            if not desc[0].isupper():
                errors.append(f"Line {lineno}: Description for '{name}' should start with a capital letter.")

            if not desc.endswith("."):
                errors.append(f"Line {lineno}: Description for '{name}' must end with a period.")

            if len(desc) > 160:
                errors.append(
                    f"Line {lineno}: Description for '{name}' is {len(desc)} chars (max 160)."
                )

    flush_section()

    for lineno, anchor in toc_anchors:
        if anchor not in headings:
            errors.append(f"Line {lineno}: TOC anchor '#{anchor}' does not match any heading.")

    return errors


def main() -> int:
    if not README_PATH.exists():
        print(f"ERROR: {README_PATH} not found.", file=sys.stderr)
        return 1

    errors = validate(README_PATH)
    if errors:
        print(f"Found {len(errors)} issue(s) in {README_PATH.name}:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(f"OK: {README_PATH.name} passed all checks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
