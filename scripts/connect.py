"""Generator for assets/generated/connect-{theme}.svg and clickable HUD buttons."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open


def render_connect(profile: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render a sleek sci-fi HUD Connect banner card."""
    w, h = 1200, 152
    t = theme

    parts = [
        svg_open(
            w,
            h,
            f"Connect with {profile['name']}",
            "Developer Universe contact footer card.",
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
        f'  <rect x="44" y="34" width="3.5" height="84" rx="1.5" fill="url(#con-line)" />',
        f'  <text x="64" y="52" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="1.4">CONNECT · @{esc(profile["username"])}</text>',
        f'  <text x="64" y="84" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="22" font-weight="700">Building software with purpose, precision and curiosity.</text>',
        f'  <text x="64" y="112" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14">Software Engineering · Automation · Systems Integration · {esc(profile["location"])}</text>',
        "",
        '  <g transform="translate(888, 44)">',
        f'    <polygon points="8,0 260,0 268,8 268,56 260,64 8,64 0,56 0,8" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'    <line x1="20" y1="0" x2="100" y2="0" stroke="{t["accent"]}" stroke-width="2" />',
        f'    <circle cx="24" cy="24" r="4" fill="{t["accent"]}">',
        '      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" />',
        "    </circle>",
        f'    <text x="38" y="28" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="12" font-weight="700">CHANNELS ONLINE</text>',
        f'    <text x="24" y="48" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">select a link below ↓</text>',
        "  </g>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"


def render_connect_button(label: str, icon_type: str, theme: dict[str, Any]) -> str:
    """Render an individual clickable chamfered HUD button SVG."""
    w, h = 210, 48
    t = theme
    accent = t["accent"] if icon_type != "linkedin" else t["secondary"]

    if icon_type == "github":
        icon = (
            f'<circle cx="8" cy="8" r="6.5" fill="none" stroke="{accent}" stroke-width="1.5" />'
            f'<circle cx="8" cy="8" r="2.5" fill="{accent}" />'
        )
    elif icon_type == "repos":
        icon = (
            f'<rect x="2.5" y="2" width="11" height="12" rx="2" fill="none" stroke="{accent}" stroke-width="1.5" />'
            f'<line x1="5.5" y1="6" x2="10.5" y2="6" stroke="{accent}" stroke-width="1.3" />'
            f'<line x1="5.5" y1="9.5" x2="9" y2="9.5" stroke="{accent}" stroke-width="1.3" />'
        )
    else:
        icon = (
            f'<rect x="1.5" y="1.5" width="13" height="13" rx="2.5" fill="none" stroke="{accent}" stroke-width="1.5" />'
            f'<text x="8" y="11.5" text-anchor="middle" fill="{accent}" font-family="{FONT_SANS}" font-size="9.5" font-weight="700">in</text>'
        )

    parts = [
        svg_open(w, h, label, f"Clickable {label} button."),
        f'  <polygon points="10,2 200,2 208,10 208,38 200,46 10,46 2,38 2,10" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.4" />',
        f'  <line x1="22" y1="2" x2="86" y2="2" stroke="{accent}" stroke-width="2.2" />',
        f'  <line x1="124" y1="46" x2="188" y2="46" stroke="{accent}" stroke-width="2" />',
        f'  <g transform="translate(22, 16)">{icon}</g>',
        f'  <text x="48" y="29" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="13.5" font-weight="700">{esc(label)}</text>',
        f'  <text x="184" y="29" text-anchor="end" fill="{accent}" font-family="{FONT_MONO}" font-size="13">→</text>',
        "</svg>",
    ]
    return "\n".join(parts) + "\n"
