"""Generator for assets/generated/workflow-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open


def render_workflow(profile: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render the 6-stage Engineering Workflow pipeline SVG."""
    w, h = 1200, 170
    t = theme
    steps = profile["workflow_steps"]

    parts = [
        svg_open(
            w,
            h,
            "Engineering Workflow Pipeline",
            "Six-stage engineering workflow: Analyze, Design, Build, Automate, Validate, Improve.",
        ),
        "  <defs>",
        '    <linearGradient id="wf-line" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["primary"]}" />',
        f'      <stop offset="50%" stop-color="{t["accent"]}" />',
        f'      <stop offset="100%" stop-color="{t["purple"]}" />',
        "    </linearGradient>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <line x1="110" y1="62" x2="1090" y2="62" stroke="{t["border"]}" stroke-width="2" />',
        '  <line x1="110" y1="62" x2="1090" y2="62" stroke="url(#wf-line)" stroke-width="2.5" stroke-dasharray="14 22">',
        '    <animate attributeName="stroke-dashoffset" values="36;0" dur="1.8s" repeatCount="indefinite" />',
        "  </line>",
    ]

    x_positions = [110, 306, 502, 698, 894, 1090]
    node_colors = [t["primary"], t["secondary"], t["accent"], t["success"], t["primary"], t["purple"]]

    for idx, step in enumerate(steps):
        x = x_positions[idx]
        c = node_colors[idx % len(node_colors)]
        parts.extend([
            f'  <g transform="translate({x}, 62)">',
            f'    <circle cx="0" cy="0" r="18" fill="{t["surface_elevated"]}" stroke="{c}" stroke-width="2" />',
            f'    <text x="0" y="4" text-anchor="middle" fill="{c}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(step["id"])}</text>',
            f'    <text x="0" y="42" text-anchor="middle" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="14" font-weight="700">{esc(step["label"])}</text>',
            f'    <text x="0" y="64" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="12">{esc(step["desc"])}</text>',
            "  </g>",
        ])

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
