"""Generator for assets/generated/engineering-ecosystem-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open


def render_ecosystem(tech_config: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render modular bento-grid Engineering Ecosystem SVG."""
    w, h = 1200, 420
    t = theme
    districts = tech_config["districts"]
    complementary = " · ".join(tech_config.get("complementary", []))

    parts = [
        svg_open(
            w,
            h,
            "Engineering Ecosystem — Technology Architecture",
            "Modular technology districts covering Frontend, Automation, Systems Integration, Enterprise Platforms, DevOps, and AI Engineering.",
        ),
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2" />',
        f'  <text x="40" y="44" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="22" font-weight="700">Engineering Ecosystem</text>',
        f'  <text x="1160" y="44" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12">modular capability districts</text>',
    ]

    # 3 columns x 2 rows bento layout
    col_w = 360
    row_h = 140
    gap_x = 20
    gap_y = 18
    start_x = 40
    start_y = 66

    for idx, dist in enumerate(districts[:6]):
        col = idx % 3
        row = idx // 3
        cx = start_x + col * (col_w + gap_x)
        cy = start_y + row * (row_h + gap_y)
        accent = t.get(dist.get("accent_key", "accent"), t["accent"])

        parts.extend([
            f'  <rect x="{cx}" y="{cy}" width="{col_w}" height="{row_h}" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.3" />',
            f'  <rect x="{cx}" y="{cy}" width="4" height="{row_h}" rx="2" fill="{accent}" />',
            f'  <text x="{cx + 18}" y="{cy + 28}" fill="{accent}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700">{esc(dist["title"].upper())}</text>',
        ])

        # Render items in clean wrapped rows of pills
        px = cx + 18
        py = cy + 44
        for item in dist["items"]:
            pill_w = max(56, len(item) * 7.6 + 20)
            if px + pill_w > cx + col_w - 14:
                px = cx + 18
                py += 30
            if py + 24 > cy + row_h - 8:
                break
            parts.extend([
                f'  <rect x="{px:.1f}" y="{py}" width="{pill_w:.1f}" height="24" rx="6" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1" />',
                f'  <text x="{(px + pill_w / 2):.1f}" y="{py + 16}" text-anchor="middle" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="11.5">{esc(item)}</text>',
            ])
            px += pill_w + 8

    # Complementary footer bar
    parts.extend([
        f'  <rect x="40" y="370" width="1120" height="32" rx="8" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />',
        f'  <text x="56" y="390" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12"><tspan fill="{t["accent"]}">complementary:</tspan> {esc(complementary)}</text>',
    ])

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
