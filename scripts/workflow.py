"""Generator for assets/generated/workflow-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open


def render_workflow(profile: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render the 6-stage Engineering Workflow pipeline SVG in unified sci-fi HUD style."""
    w, h = 1200, 194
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
        '    <linearGradient id="wf-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="wf-line" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["primary"]}" />',
        f'      <stop offset="50%" stop-color="{t["accent"]}" />',
        f'      <stop offset="100%" stop-color="{t["secondary"]}" />',
        "    </linearGradient>",
        '    <pattern id="wf-grid" width="36" height="36" patternUnits="userSpaceOnUse">',
        f'      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="0.4" />',
        "    </pattern>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#wf-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#wf-grid)" />',
        f'  <path d="M 18 36 V 18 H 36" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <path d="M {w - 36} 18 H {w - 18} V 36" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <text x="44" y="40" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="18" font-weight="700">Engineering Pipeline</text>',
        f'  <text x="1156" y="39" text-anchor="end" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11.5">continuous delivery loop</text>',
        "",
        f'  <line x1="110" y1="88" x2="1090" y2="88" stroke="{t["border"]}" stroke-width="2" />',
        '  <line x1="110" y1="88" x2="1090" y2="88" stroke="url(#wf-line)" stroke-width="2.5" stroke-dasharray="14 22">',
        '    <animate attributeName="stroke-dashoffset" values="36;0" dur="1.8s" repeatCount="indefinite" />',
        "  </line>",
        f'  <circle cx="110" cy="88" r="4" fill="{t["accent"]}">',
        '    <animate attributeName="cx" values="110;1090;110" dur="7.5s" repeatCount="indefinite" />',
        "  </circle>",
    ]

    x_positions = [110, 306, 502, 698, 894, 1090]
    node_colors = [t["primary"], t["secondary"], t["accent"], t["secondary"], t["primary"], t["accent"]]

    for idx, step in enumerate(steps):
        x = x_positions[idx]
        c = node_colors[idx]
        delay = idx * 0.4
        parts.extend([
            f'  <g transform="translate({x}, 88)">',
            f'    <circle cx="0" cy="0" r="24" fill="none" stroke="{c}" stroke-width="1" opacity="0.35">',
            f'      <animate attributeName="r" values="20;27;20" dur="2.8s" begin="{delay:.1f}s" repeatCount="indefinite" />',
            f'      <animate attributeName="opacity" values="0.5;0.1;0.5" dur="2.8s" begin="{delay:.1f}s" repeatCount="indefinite" />',
            "    </circle>",
            f'    <circle cx="0" cy="0" r="18" fill="{t["surface_elevated"]}" stroke="{c}" stroke-width="2" />',
            f'    <text x="0" y="4" text-anchor="middle" fill="{c}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{esc(step["id"])}</text>',
            f'    <text x="0" y="42" text-anchor="middle" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="13.5" font-weight="700">{esc(step["label"])}</text>',
            f'    <text x="0" y="62" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">{esc(step["desc"])}</text>',
            "  </g>",
        ])

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
