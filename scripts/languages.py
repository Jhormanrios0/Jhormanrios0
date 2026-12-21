"""Generator for assets/generated/languages-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_bytes, svg_open


def render_languages(
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Language Intelligence SVG in the unified sci-fi HUD aesthetic with animated bars."""
    w, h = 1200, 326
    t = theme
    lang_data = (github_data or {}).get("languages")

    parts = [
        svg_open(
            w,
            h,
            "Language Intelligence — Public Repository Distribution",
            "Byte-share distribution across own non-fork, non-archived public GitHub repositories with animated loading bars.",
        ),
        "  <defs>",
        '    <linearGradient id="lang-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <pattern id="lang-grid" width="36" height="36" patternUnits="userSpaceOnUse">',
        f'      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="0.4" />',
        "    </pattern>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#lang-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#lang-grid)" />',
        f'  <path d="M 18 38 V 18 H 38" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <path d="M {w - 38} 18 H {w - 18} V 38" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <text x="44" y="46" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="21" font-weight="700">Language Intelligence</text>',
        f'  <text x="1156" y="45" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">filter: own · non-fork · non-archived public repos</text>',
    ]

    if not lang_data or not lang_data.get("items"):
        parts.extend([
            f'  <rect x="44" y="72" width="1112" height="208" rx="12" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
            f'  <text x="600" y="168" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="14" font-weight="700">AWAITING LIVE REPOSITORY LANGUAGE DATA</text>',
            f'  <text x="600" y="196" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">Byte distribution is computed from public GitHub API data only (never estimated).</text>',
        ])
    else:
        palette = [
            t["accent"],
            t["secondary"],
            t["primary"],
            "#0EA5E9",
            "#60A5FA",
            "#0284C7",
            "#93C5FD",
            t["text_secondary"],
        ]
        items = lang_data["items"][:8]

        # Composite stacked telemetry bar across top
        parts.extend([
            f'  <clipPath id="comp-clip"><rect x="44" y="66" width="1112" height="10" rx="5" /></clipPath>',
            f'  <rect x="44" y="66" width="1112" height="10" rx="5" fill="{t["surface_elevated"]}" />',
            '  <g clip-path="url(#comp-clip)">',
        ])
        comp_x = 44.0
        for idx, item in enumerate(items):
            seg_w = max(3.0, (item["share"] / 100.0) * 1112.0)
            color = palette[idx % len(palette)]
            parts.append(
                f'    <rect x="{comp_x:.1f}" y="66" width="{seg_w:.1f}" height="10" fill="{color}" />'
            )
            comp_x += seg_w
        parts.append("  </g>")

        # Chamfered 2-column animated progress bars
        bar_max_w = 504.0
        for idx, item in enumerate(items):
            col = idx // 4
            row = idx % 4
            bx = 44 + col * 572
            by = 94 + row * 50
            color = palette[idx % len(palette)]
            fill_w = max(6.0, (item["share"] / 100.0) * bar_max_w)
            delay = idx * 0.12

            parts.extend([
                f'  <rect x="{bx}" y="{by}" width="540" height="40" rx="8" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1" />',
                f'  <circle cx="{bx + 16}" cy="{by + 15}" r="3.5" fill="{color}" />',
                f'  <text x="{bx + 28}" y="{by + 19}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="13" font-weight="600">{esc(item["name"])}</text>',
                f'  <text x="{bx + 522}" y="{by + 19}" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">{item["share"]:.1f}% · {esc(format_bytes(item["bytes"]))}</text>',
                f'  <rect x="{bx + 18}" y="{by + 27}" width="{bar_max_w:.0f}" height="6" rx="3" fill="{t["surface_elevated"]}" />',
                f'  <rect x="{bx + 18}" y="{by + 27}" width="0" height="6" rx="3" fill="{color}">',
                f'    <animate attributeName="width" from="0" to="{fill_w:.1f}" dur="0.95s" begin="{delay:.2f}s" fill="freeze" calcMode="spline" keySplines="0.22 1 0.36 1" />',
                "  </rect>",
            ])

        parts.append(
            f'  <text x="44" y="308" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">Analyzed {lang_data["repo_count"]} repositories ({esc(format_bytes(lang_data["total_bytes"]))} total). Byte share reflects repo volume, not skill level.</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
