"""Generator for assets/generated/engineering-ecosystem-{theme}.svg.

Renders modular bento-grid technology cards with inline vector icons
(100% self-contained, zero external image dependencies).
"""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open


def _tech_icon(name: str, fallback_color: str) -> str:
    """Return a crisp 16x16 inline SVG glyph group for a technology."""
    key = name.lower()

    if key == "javascript":
        return (
            '<rect x="0" y="0" width="16" height="16" rx="3" fill="#F7DF1E" />'
            '<text x="8" y="12" text-anchor="middle" fill="#0F172A" font-family="ui-monospace, monospace" font-size="9" font-weight="800">JS</text>'
        )
    if key == "typescript":
        return (
            '<rect x="0" y="0" width="16" height="16" rx="3" fill="#3178C6" />'
            '<text x="8" y="12" text-anchor="middle" fill="#FFFFFF" font-family="ui-monospace, monospace" font-size="9" font-weight="800">TS</text>'
        )
    if key == "vue.js":
        return (
            '<polygon points="1,2 8,14 15,2 12,2 8,9 4,2" fill="#41B883" />'
            '<polygon points="4.5,2 8,8 11.5,2 9.5,2 8,4.6 6.5,2" fill="#35495E" />'
        )
    if key == "react":
        return (
            '<circle cx="8" cy="8" r="1.8" fill="#61DAFB" />'
            '<ellipse cx="8" cy="8" rx="6.8" ry="2.6" fill="none" stroke="#61DAFB" stroke-width="1.1" />'
            '<ellipse cx="8" cy="8" rx="6.8" ry="2.6" fill="none" stroke="#61DAFB" stroke-width="1.1" transform="rotate(60 8 8)" />'
            '<ellipse cx="8" cy="8" rx="6.8" ry="2.6" fill="none" stroke="#61DAFB" stroke-width="1.1" transform="rotate(120 8 8)" />'
        )
    if key == "astro":
        return (
            '<path d="M8 1.5 L13 13.5 L10.2 13.5 L8 8 L5.8 13.5 L3 13.5 Z" fill="#FF5D01" />'
            '<circle cx="8" cy="13.5" r="1.6" fill="#FF5D01" />'
        )
    if key == "html5":
        return (
            '<polygon points="2,1 14,1 13,13 8,15 3,13" fill="#E34F26" />'
            '<path d="M5 4.5 H11 L10.7 6.5 H6.8 L7 8.5 H10.5 L10 11.5 L8 12.2 L6 11.5 L5.8 9.8" fill="none" stroke="#FFFFFF" stroke-width="1.2" />'
        )
    if key == "css3":
        return (
            '<polygon points="2,1 14,1 13,13 8,15 3,13" fill="#1572B6" />'
            '<path d="M5 4.5 H11 L10.5 8 H6.2 L10.3 8 L10 11.5 L8 12.2 L6 11.5" fill="none" stroke="#FFFFFF" stroke-width="1.2" />'
        )
    if key == "tailwind css":
        return (
            '<path d="M2 7 C3.5 4.5 6 4.5 8 6.5 C10 8.5 12 8.5 14 6.5 C12.5 9 10 9 8 7 C6 5 4 5 2 7 Z" fill="#38BDF8" />'
            '<path d="M2 11 C3.5 8.5 6 8.5 8 10.5 C10 12.5 12 12.5 14 10.5 C12.5 13 10 13 8 11 C6 9 4 9 2 11 Z" fill="#38BDF8" />'
        )
    if key == "powershell":
        return (
            '<rect x="1" y="2" width="14" height="12" rx="2.5" fill="#2563EB" />'
            '<path d="M4.5 6 L7.5 8.5 L4.5 11 M8.5 11 H11.5" fill="none" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round" />'
        )
    if key == "python":
        return (
            '<path d="M8 1.5 C5 1.5 5 3.5 5 5.5 H9 V6.5 H4 C2.5 6.5 2 8 2 9.5 C2 11 2.5 12.5 4 12.5 H5.5 V10.5 C5.5 9 6.5 8 8 8 H10.5 C11.8 8 12.5 7 12.5 5.5 V3.5 C12.5 2 11 1.5 8 1.5 Z" fill="#3776AB" />'
            '<path d="M8 14.5 C11 14.5 11 12.5 11 10.5 H7 V9.5 H12 C13.5 9.5 14 8 14 6.5 C14 5 13.5 3.5 12 3.5 H10.5 V5.5 C10.5 7 9.5 8 8 8 H5.5 C4.2 8 3.5 9 3.5 10.5 V12.5 C3.5 14 5 14.5 8 14.5 Z" fill="#FFD43B" opacity="0.9" />'
        )
    if "sharepoint" in key or "microsoft" in key:
        return (
            '<circle cx="6.5" cy="6.5" r="4.5" fill="#038387" />'
            '<circle cx="10.5" cy="10" r="3.8" fill="#37C6D0" />'
            '<rect x="1.5" y="4.5" width="7" height="7" rx="1.2" fill="#005A5E" />'
            '<text x="5" y="10" text-anchor="middle" fill="#FFFFFF" font-family="system-ui, sans-serif" font-size="6.5" font-weight="700">S</text>'
        )
    if "rest" in key or "json" in key or "http" in key:
        return (
            '<circle cx="3.5" cy="8" r="2" fill="#38BDF8" />'
            '<circle cx="12.5" cy="4" r="2" fill="#22D3EE" />'
            '<circle cx="12.5" cy="12" r="2" fill="#22D3EE" />'
            '<path d="M5.3 7.2 L10.7 4.8 M5.3 8.8 L10.7 11.2" stroke="#38BDF8" stroke-width="1.3" />'
        )
    if "websocket" in key:
        return (
            '<path d="M3 5 H12 L9.5 2.5 M13 11 H4 L6.5 13.5" fill="none" stroke="#22D3EE" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" />'
        )
    if "cloudflare" in key or "hono" in key:
        return (
            '<path d="M4.5 12 H12.5 C13.8 12 14.5 11 14.5 9.8 C14.5 8.6 13.6 7.8 12.4 7.7 C12 5.7 10.3 4.5 8.3 4.5 C6.2 4.5 4.6 5.9 4.3 7.8 C3 8 2 9 2 10.2 C2 11.3 3 12 4.5 12 Z" fill="#F38020" />'
        )
    if "supabase" in key:
        return '<polygon points="9,1.5 3,9 8,9 7,14.5 13,7 8,7" fill="#3ECF8E" />'
    if key == "git":
        return (
            '<rect x="3" y="3" width="10" height="10" rx="2" transform="rotate(45 8 8)" fill="#F05032" />'
            '<circle cx="8" cy="5.5" r="1.2" fill="#FFFFFF" />'
            '<circle cx="8" cy="10.5" r="1.2" fill="#FFFFFF" />'
            '<line x1="8" y1="6.7" x2="8" y2="9.3" stroke="#FFFFFF" stroke-width="1.2" />'
        )
    if "github" in key or "dependabot" in key or "sha" in key:
        return (
            '<circle cx="8" cy="8" r="6.5" fill="none" stroke="#8B5CF6" stroke-width="1.5" />'
            '<circle cx="8" cy="8" r="2.5" fill="#8B5CF6" />'
        )
    if key == "docker":
        return (
            '<rect x="2" y="8" width="12" height="4.5" rx="1.5" fill="#2496ED" />'
            '<rect x="4" y="5" width="2.5" height="2.3" fill="#2496ED" />'
            '<rect x="7" y="5" width="2.5" height="2.3" fill="#2496ED" />'
            '<rect x="7" y="2.3" width="2.5" height="2.3" fill="#38BDF8" />'
        )
    if key == "figma":
        return (
            '<circle cx="6" cy="4" r="2" fill="#F24E1E" />'
            '<circle cx="10" cy="4" r="2" fill="#FF7262" />'
            '<circle cx="6" cy="8" r="2" fill="#A259FF" />'
            '<circle cx="10" cy="8" r="2" fill="#1ABCFE" />'
            '<circle cx="6" cy="12" r="2" fill="#0ACF83" />'
        )
    if "ai" in key or "prompt" in key:
        return (
            '<path d="M8 1.5 L9.4 6.6 L14.5 8 L9.4 9.4 L8 14.5 L6.6 9.4 L1.5 8 L6.6 6.6 Z" fill="#22D3EE" />'
        )

    # Clean geometric fallback
    return (
        f'<rect x="2" y="2" width="12" height="12" rx="3" fill="none" stroke="{fallback_color}" stroke-width="1.5" />'
        f'<circle cx="8" cy="8" r="2.5" fill="{fallback_color}" />'
    )


def render_ecosystem(tech_config: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render modular bento-grid Engineering Ecosystem SVG with vector icons."""
    w, h = 1200, 560
    t = theme
    districts = tech_config["districts"]
    complementary = " · ".join(tech_config.get("complementary", []))

    parts = [
        svg_open(
            w,
            h,
            "Engineering Ecosystem — Technology Architecture",
            "Modular technology cards with vector icons across Frontend, Automation, Systems Integration, Enterprise Platforms, DevOps, and AI Engineering.",
        ),
        "  <defs>",
        '    <linearGradient id="eco-top" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["primary"]}" />',
        f'      <stop offset="50%" stop-color="{t["accent"]}" />',
        f'      <stop offset="100%" stop-color="{t["purple"]}" />',
        "    </linearGradient>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2" />',
        f'  <text x="40" y="46" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="22" font-weight="700">Engineering Ecosystem</text>',
        f'  <text x="40" y="68" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">Core capabilities, platforms, and automation tooling organized by domain</text>',
        f'  <text x="1160" y="46" text-anchor="end" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12">6 capability districts</text>',
    ]

    col_w = 360
    row_h = 194
    gap_x = 20
    gap_y = 18
    start_x = 40
    start_y = 88

    for idx, dist in enumerate(districts[:6]):
        col = idx % 3
        row = idx // 3
        cx = start_x + col * (col_w + gap_x)
        cy = start_y + row * (row_h + gap_y)
        accent = t.get(dist.get("accent_key", "accent"), t["accent"])

        parts.extend([
            f'  <rect x="{cx}" y="{cy}" width="{col_w}" height="{row_h}" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.4" />',
            f'  <rect x="{cx}" y="{cy}" width="{col_w}" height="4" rx="2" fill="{accent}" />',
            f'  <text x="{cx + 18}" y="{cy + 30}" fill="{accent}" font-family="{FONT_MONO}" font-size="12" font-weight="700" letter-spacing="0.6">{esc(dist["title"].upper())}</text>',
            f'  <line x1="{cx + 16}" y1="{cy + 42}" x2="{cx + col_w - 16}" y2="{cy + 42}" stroke="{t["border"]}" stroke-width="1" />',
        ])

        # 2-column grid of icon + label mini-cards inside each district
        tile_w = 158
        tile_h = 28
        for t_idx, item in enumerate(dist["items"][:8]):
            t_col = t_idx % 2
            t_row = t_idx // 2
            tx = cx + 16 + t_col * (tile_w + 12)
            ty = cy + 52 + t_row * (tile_h + 7)
            icon_svg = _tech_icon(item, accent)
            label = item if len(item) <= 18 else item[:16] + "…"

            parts.extend([
                f'  <rect x="{tx}" y="{ty}" width="{tile_w}" height="{tile_h}" rx="7" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="0.9" />',
                f'  <g transform="translate({tx + 7}, {ty + 6})">{icon_svg}</g>',
                f'  <text x="{tx + 29}" y="{ty + 18}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="11.5" font-weight="500">{esc(label)}</text>',
            ])

    # Complementary footer bar
    parts.extend([
        f'  <rect x="40" y="508" width="1120" height="34" rx="9" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />',
        f'  <text x="58" y="529" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12"><tspan fill="{t["accent"]}">complementary:</tspan> {esc(complementary)}</text>',
    ])

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
