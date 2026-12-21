"""Generator for assets/generated/languages-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_bytes, svg_open


def render_languages(
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Language Intelligence SVG from real public repository byte counts."""
    w, h = 1200, 300
    t = theme
    lang_data = (github_data or {}).get("languages")

    parts = [
        svg_open(
            w,
            h,
            "Language Intelligence — Public Repository Distribution",
            "Byte-share distribution across own non-fork, non-archived public GitHub repositories.",
        ),
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="16" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <text x="40" y="44" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="20" font-weight="700">Language Intelligence</text>',
        f'  <text x="1160" y="44" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">filter: own · non-fork · non-archived public repos</text>',
    ]

    if not lang_data or not lang_data.get("items"):
        parts.extend([
            f'  <rect x="40" y="72" width="1120" height="184" rx="12" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
            f'  <text x="600" y="154" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="14" font-weight="700">AWAITING LIVE REPOSITORY LANGUAGE DATA</text>',
            f'  <text x="600" y="182" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">Byte distribution is computed from public GitHub API data only (never estimated).</text>',
        ])
    else:
        palette = [t["accent"], t["primary"], t["secondary"], t["purple"], t["success"], t["primary"], t["secondary"], t["accent"]]
        items = lang_data["items"][:8]
        bar_max_w = 520.0
        for idx, item in enumerate(items):
            col = idx // 4
            row = idx % 4
            bx = 40 + col * 580
            by = 78 + row * 48
            color = palette[idx % len(palette)]
            fill_w = max(6.0, (item["share"] / 100.0) * bar_max_w)

            parts.extend([
                f'  <text x="{bx}" y="{by + 14}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="13.5" font-weight="600">{esc(item["name"])}</text>',
                f'  <text x="{bx + 540}" y="{by + 14}" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12">{item["share"]:.1f}% · {esc(format_bytes(item["bytes"]))}</text>',
                f'  <rect x="{bx}" y="{by + 22}" width="540" height="10" rx="5" fill="{t["surface_elevated"]}" />',
                f'  <rect x="{bx}" y="{by + 22}" width="{fill_w:.1f}" height="10" rx="5" fill="{color}" />',
            ])

        parts.append(
            f'  <text x="40" y="278" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">Analyzed {lang_data["repo_count"]} repositories ({esc(format_bytes(lang_data["total_bytes"]))} total). Byte share reflects repo volume, not skill level.</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
