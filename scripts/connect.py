"""Generator for assets/generated/connect-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open


def render_connect(profile: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render a sleek sci-fi HUD Connect footer card."""
    w, h = 1200, 176
    t = theme

    parts = [
        svg_open(
            w,
            h,
            f"Connect with {profile['name']}",
            "Developer Universe contact footer card with GitHub and LinkedIn channels.",
        ),
        "  <defs>",
        '    <linearGradient id="con-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="con-line" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["primary"]}" />',
        f'      <stop offset="50%" stop-color="{t["accent"]}" />',
        f'      <stop offset="100%" stop-color="{t["secondary"]}" />',
        "    </linearGradient>",
        '    <pattern id="con-grid" width="36" height="36" patternUnits="userSpaceOnUse">',
        f'      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="0.4" />',
        "    </pattern>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#con-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#con-grid)" />',
        f'  <path d="M 18 36 V 18 H 36" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <path d="M {w - 36} 18 H {w - 18} V 36" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <path d="M 18 {h - 36} V {h - 18} H 36" fill="none" stroke="{t["secondary"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <path d="M {w - 36} {h - 18} H {w - 18} V {h - 36}" fill="none" stroke="{t["secondary"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        "",
        "  <!-- Left Identity & Quote -->",
        f'  <rect x="44" y="42" width="3.5" height="92" rx="1.5" fill="url(#con-line)" />',
        f'  <text x="64" y="60" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="1.4">CONNECT · @{esc(profile["username"])}</text>',
        f'  <text x="64" y="92" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="22" font-weight="700">Building software with purpose, precision and curiosity.</text>',
        f'  <text x="64" y="122" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14">Software Engineering · Automation · Systems Integration · {esc(profile["location"])}</text>',
        "",
        "  <!-- Right Chamfered Channel Badges -->",
        '  <g transform="translate(810, 44)">',
        f'    <polygon points="10,0 336,0 346,10 346,78 336,88 10,88 0,78 0,10" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.3" />',
        f'    <line x1="24" y1="0" x2="120" y2="0" stroke="{t["accent"]}" stroke-width="2.2" />',
        f'    <line x1="226" y1="88" x2="322" y2="88" stroke="{t["secondary"]}" stroke-width="2.2" />',
        f'    <circle cx="24" cy="28" r="4" fill="{t["accent"]}">',
        '      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" />',
        "    </circle>",
        f'    <text x="38" y="32" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="13" font-weight="700">github.com/{esc(profile["username"])}</text>',
        f'    <circle cx="24" cy="60" r="4" fill="{t["secondary"]}" />',
        f'    <text x="38" y="64" fill="{t["secondary"]}" font-family="{FONT_MONO}" font-size="13">linkedin.com/in/jhorman-rios</text>',
        "  </g>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"
