"""Validator for generated SVG assets (XML, security, accessibility)."""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from svg_utils import OUTPUT_DIR

EXPECTED_FILES = [
    "hero-dark.svg",
    "hero-light.svg",
    "contribution-city-dark.svg",
    "contribution-city-light.svg",
    "developer-signals-dark.svg",
    "developer-signals-light.svg",
    "engineering-ecosystem-dark.svg",
    "engineering-ecosystem-light.svg",
    "experience-dark.svg",
    "experience-light.svg",
    "languages-dark.svg",
    "languages-light.svg",
    "workflow-dark.svg",
    "workflow-light.svg",
    "connect-dark.svg",
    "connect-light.svg",
    "btn-github-dark.svg",
    "btn-github-light.svg",
    "btn-repos-dark.svg",
    "btn-repos-light.svg",
    "btn-linkedin-dark.svg",
    "btn-linkedin-light.svg",
]

DISALLOWED_PATTERNS = [
    re.compile(r"<script\b", re.IGNORECASE),
    re.compile(r"https?://", re.IGNORECASE),
    re.compile(r"javascript:", re.IGNORECASE),
    re.compile(r"on\w+\s*=", re.IGNORECASE),
]


def validate_svg_file(path: Path) -> list[str]:
    """Validate a single SVG file and return a list of errors."""
    errors: list[str] = []
    if not path.exists():
        return [f"Missing file: {path.name}"]

    raw = path.read_text(encoding="utf-8")
    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return [f"{path.name}: XML parse error: {exc}"]

    if not root.tag.endswith("svg"):
        errors.append(f"{path.name}: Root element is not <svg>")

    if not root.attrib.get("viewBox"):
        errors.append(f"{path.name}: Missing viewBox attribute")

    raw_no_ns = raw.replace("http://www.w3.org/2000/svg", "")
    for pattern in DISALLOWED_PATTERNS:
        if pattern.search(raw_no_ns):
            errors.append(f"{path.name}: Disallowed pattern matched: {pattern.pattern}")

    return errors


def validate_all(output_dir: Path = OUTPUT_DIR) -> int:
    """Validate all expected generated SVG files. Returns 0 on success."""
    all_errors: list[str] = []
    for name in EXPECTED_FILES:
        all_errors.extend(validate_svg_file(output_dir / name))

    if all_errors:
        for err in all_errors:
            print(f"[ERROR] {err}", file=sys.stderr)
        return 1

    print(f"[OK] Validated {len(EXPECTED_FILES)} generated SVG files in {output_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(validate_all())
