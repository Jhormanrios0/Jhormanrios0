"""Shared SVG helpers, theme/config loaders, and XML escaping."""

from __future__ import annotations

import html
import json
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
CONFIG_DIR = ROOT_DIR / "config"
OUTPUT_DIR = ROOT_DIR / "assets" / "generated"

FONT_SANS = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def esc(value: Any) -> str:
    """Escape text safely for SVG/XML nodes."""
    return html.escape(str(value), quote=True)


def load_json(filename: str) -> dict[str, Any]:
    """Load a JSON configuration file from config/."""
    path = CONFIG_DIR / filename
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def ensure_output_dir() -> Path:
    """Ensure assets/generated exists and return its Path."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    return OUTPUT_DIR


def svg_open(width: int, height: int, title: str, desc: str) -> str:
    """Return standard accessible SVG opening tag with title and desc."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="{width}" height="{height}" role="img" aria-labelledby="svg-title svg-desc">\n'
        f'  <title id="svg-title">{esc(title)}</title>\n'
        f'  <desc id="svg-desc">{esc(desc)}</desc>\n'
    )


def format_number(num: int | float) -> str:
    """Format integers with thousands separators."""
    return f"{int(num):,}"


def format_bytes(num_bytes: int) -> str:
    """Format byte counts into human-readable KB/MB."""
    if num_bytes >= 1_000_000:
        return f"{num_bytes / 1_000_000:.1f} MB"
    if num_bytes >= 1_000:
        return f"{num_bytes / 1_000:.1f} KB"
    return f"{num_bytes} B"
