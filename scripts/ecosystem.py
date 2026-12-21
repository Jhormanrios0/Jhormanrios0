"""Generator for assets/generated/engineering-ecosystem-{theme}.svg.

Renders modular sci-fi HUD technology districts with inline vector icons,
circuit connections, and subtle animated data pulses.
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
    if "html5" in key or "css3" in key:
        return (
            '<polygon points="2,1 14,1 13,13 8,15 3,13" fill="#E34F26" />'
            '<path d="M5 4.5 H11 L10.7 6.5 H6.8 L7 8.5 H10.5 L10 11.5 L8 12.2 L6 11.5 L5.8 9.8" fill="none" stroke="#FFFFFF" stroke-width="1.2" />'
        )
    if key == "seo":
        return (
            '<circle cx="7" cy="7" r="4.5" fill="none" stroke="#22D3EE" stroke-width="1.5" />'
            '<line x1="10.5" y1="10.5" x2="14" y2="14" stroke="#22D3EE" stroke-width="1.6" stroke-linecap="round" />'
        )
    if key == "data analysis":
        return (
            '<rect x="2" y="9" width="2.8" height="5" rx="0.8" fill="#38BDF8" />'
            '<rect x="6.6" y="5.5" width="2.8" height="8.5" rx="0.8" fill="#22D3EE" />'
            '<rect x="11.2" y="2.5" width="2.8" height="11.5" rx="0.8" fill="#3B82F6" />'
        )
    if key == "apps script":
        return (
            '<path d="M4 3 L12 8 L4 13 Z" fill="#4285F4" />'
            '<circle cx="12" cy="8" r="2.2" fill="#34A853" />'
        )
    if key == "postgresql" or key == "sql":
        return (
            '<ellipse cx="8" cy="4" rx="5.5" ry="2.2" fill="none" stroke="#38BDF8" stroke-width="1.3" />'
            '<path d="M2.5 4 V12 C2.5 13.2 5 14.2 8 14.2 C11 14.2 13.5 13.2 13.5 12 V4" fill="none" stroke="#38BDF8" stroke-width="1.3" />'
            '<path d="M2.5 8 C2.5 9.2 5 10.2 8 10.2 C11 10.2 13.5 9.2 13.5 8" fill="none" stroke="#22D3EE" stroke-width="1.1" />'
        )
    if key == ".net":
        return (
            '<rect x="0.5" y="2" width="15" height="12" rx="3" fill="#512BD4" />'
            '<text x="8" y="10.5" text-anchor="middle" fill="#FFFFFF" font-family="ui-monospace, monospace" font-size="7" font-weight="800">.NET</text>'
        )
    if key == "iis" or key == "virtual machines":
        return (
            '<rect x="2" y="2.5" width="12" height="4.5" rx="1.2" fill="none" stroke="#38BDF8" stroke-width="1.3" />'
            '<rect x="2" y="9" width="12" height="4.5" rx="1.2" fill="none" stroke="#22D3EE" stroke-width="1.3" />'
            '<circle cx="4.5" cy="4.7" r="0.9" fill="#38BDF8" />'
            '<circle cx="4.5" cy="11.2" r="0.9" fill="#22D3EE" />'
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
            '<circle cx="8" cy="8" r="6.5" fill="none" stroke="#38BDF8" stroke-width="1.5" />'
            '<circle cx="8" cy="8" r="2.5" fill="#22D3EE" />'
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
        return '<path d="M8 1.5 L9.4 6.6 L14.5 8 L9.4 9.4 L8 14.5 L6.6 9.4 L1.5 8 L6.6 6.6 Z" fill="#22D3EE" />'

    return (
        f'<rect x="2" y="2" width="12" height="12" rx="3" fill="none" stroke="{fallback_color}" stroke-width="1.5" />'
        f'<circle cx="8" cy="8" r="2.5" fill="{fallback_color}" />'
    )


def _short_label(name: str) -> str:
    """Keep technical names crisp without awkward ellipsis truncation."""
    aliases = {
        "Microsoft SharePoint": "SharePoint",
        "SharePoint REST API": "SharePoint REST",
        "Institutional Portals": "Gov Portals",
        "Cloudflare Workers": "CF Workers",
        "Prompt Engineering": "Prompt Eng.",
        "Automated Backups": "Auto Backups",
    }
    return aliases.get(name, name)


def render_ecosystem(tech_config: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render unified sci-fi HUD Engineering Ecosystem SVG with icons and circuit pulses."""
    w, h = 1200, 566
    t = theme
    districts = tech_config["districts"]
    complementary = " · ".join(tech_config.get("complementary", []))

    parts = [
        svg_open(
            w,
            h,
            "Engineering Ecosystem — Technology Architecture",
            "Sci-fi HUD technology districts with vector icons and animated circuit connectors.",
        ),
        "  <defs>",
        '    <linearGradient id="eco-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <pattern id="eco-grid" width="36" height="36" patternUnits="userSpaceOnUse">',
        f'      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="0.4" />',
        "    </pattern>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#eco-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#eco-grid)" />',
        f'  <path d="M 18 38 V 18 H 38" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <path d="M {w - 38} 18 H {w - 18} V 38" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <text x="40" y="46" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="22" font-weight="700">Engineering Ecosystem</text>',
        f'  <text x="40" y="68" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">Core capabilities, platforms, and automation tooling organized by domain</text>',
        f'  <text x="1160" y="46" text-anchor="end" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12">6 capability districts</text>',
        "",
        "  <!-- Animated Circuit Connectors Between Districts -->",
        f'  <line x1="400" y1="185" x2="796" y2="185" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <line x1="400" y1="398" x2="796" y2="398" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <line x1="220" y1="278" x2="220" y2="308" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <line x1="600" y1="278" x2="600" y2="308" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <line x1="980" y1="278" x2="980" y2="308" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <circle cx="400" cy="185" r="3" fill="{t["accent"]}">',
        '    <animate attributeName="cx" values="400;796;400" dur="5.5s" repeatCount="indefinite" />',
        "  </circle>",
        f'  <circle cx="796" cy="398" r="3" fill="{t["secondary"]}">',
        '    <animate attributeName="cx" values="796;400;796" dur="6.2s" repeatCount="indefinite" />',
        "  </circle>",
    ]

    col_w = 360
    row_h = 194
    gap_x = 20
    gap_y = 20
    start_x = 40
    start_y = 88

    # Unified cyan/electric-blue accents per district
    district_accents = [t["accent"], t["secondary"], t["primary"], t["secondary"], t["accent"], t["primary"]]

    for idx, dist in enumerate(districts[:6]):
        col = idx % 3
        row = idx // 3
        cx = start_x + col * (col_w + gap_x)
        cy = start_y + row * (row_h + gap_y)
        accent = district_accents[idx]
        ch = 10
        card_pts = (
            f"{cx + ch},{cy} {cx + col_w - ch},{cy} {cx + col_w},{cy + ch} "
            f"{cx + col_w},{cy + row_h - ch} {cx + col_w - ch},{cy + row_h} {cx + ch},{cy + row_h} "
            f"{cx},{cy + row_h - ch} {cx},{cy + ch}"
        )
        pulse_delay = idx * 0.4

        parts.extend([
            f'  <polygon points="{card_pts}" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.3" />',
            f'  <line x1="{cx + 20}" y1="{cy}" x2="{cx + 110}" y2="{cy}" stroke="{accent}" stroke-width="2.5" />',
            f'  <circle cx="{cx + col_w - 22}" cy="{cy + 24}" r="3" fill="{accent}">',
            f'    <animate attributeName="opacity" values="0.3;1;0.3" dur="2.4s" begin="{pulse_delay:.1f}s" repeatCount="indefinite" />',
            "  </circle>",
            f'  <text x="{cx + 18}" y="{cy + 29}" fill="{accent}" font-family="{FONT_MONO}" font-size="11.5" font-weight="700" letter-spacing="0.8">{esc(dist["title"].upper())}</text>',
            f'  <line x1="{cx + 16}" y1="{cy + 41}" x2="{cx + col_w - 16}" y2="{cy + 41}" stroke="{t["border"]}" stroke-width="1" />',
        ])

        tile_w = 158
        tile_h = 28
        for t_idx, item in enumerate(dist["items"][:8]):
            t_col = t_idx % 2
            t_row = t_idx // 2
            tx = cx + 16 + t_col * (tile_w + 12)
            ty = cy + 51 + t_row * (tile_h + 7)
            icon_svg = _tech_icon(item, accent)
            label = _short_label(item)

            parts.extend([
                f'  <rect x="{tx}" y="{ty}" width="{tile_w}" height="{tile_h}" rx="6" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="0.9" />',
                f'  <g transform="translate({tx + 7}, {ty + 6})">{icon_svg}</g>',
                f'  <text x="{tx + 28}" y="{ty + 18}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="11.2" font-weight="500">{esc(label)}</text>',
            ])

    # Complementary footer bar (chamfered)
    parts.extend([
        f'  <polygon points="48,512 1152,512 1160,520 1160,538 1152,546 48,546 40,538 40,520" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.1" />',
        f'  <rect x="40" y="519" width="3" height="20" fill="{t["accent"]}" />',
        f'  <text x="58" y="533" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12"><tspan fill="{t["accent"]}">complementary:</tspan> {esc(complementary)}</text>',
    ])

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
