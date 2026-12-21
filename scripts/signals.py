"""Generator for assets/generated/developer-signals-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def render_signals(
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Developer Signals SVG in the unified sci-fi HUD aesthetic."""
    w, h = 1200, 236
    t = theme
    signals = (github_data or {}).get("signals")
    fetched_at = (github_data or {}).get("fetched_at", "Awaiting GitHub API sync")

    parts = [
        svg_open(
            w,
            h,
            "Developer Signals — GitHub Telemetry",
            "Verified GitHub activity and repository signals in a unified sci-fi HUD telemetry strip.",
        ),
        "  <defs>",
        '    <linearGradient id="sig-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="sig-strip" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="0.88" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0.98" />',
        "    </linearGradient>",
        '    <linearGradient id="sig-pulse" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0" />',
        f'      <stop offset="50%" stop-color="{t["accent"]}" stop-opacity="0.9" />',
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0" />',
        "    </linearGradient>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#sig-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <path d="M 18 38 V 18 H 38" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <path d="M {w - 38} 18 H {w - 18} V 38" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.7" />',
        f'  <text x="44" y="46" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="21" font-weight="700">Developer Signals</text>',
        f'  <circle cx="916" cy="41" r="3.5" fill="{t["accent"]}">',
        '    <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" />',
        "  </circle>",
        f'  <text x="1156" y="45" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">public telemetry · {esc(fetched_at)}</text>',
    ]

    if not signals:
        parts.extend([
            f'  <rect x="44" y="72" width="1112" height="126" rx="12" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
            f'  <text x="600" y="128" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="14" font-weight="700">AWAITING LIVE GITHUB SIGNALS</text>',
            f'  <text x="600" y="156" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">No simulated numbers are displayed. Metrics populate automatically via GitHub Actions.</text>',
        ])
    else:
        dx, dy, dw, dh = 44, 72, 1112, 128
        ch = 12
        dock_pts = (
            f"{dx + ch},{dy} {dx + dw - ch},{dy} {dx + dw},{dy + ch} "
            f"{dx + dw},{dy + dh - ch} {dx + dw - ch},{dy + dh} {dx + ch},{dy + dh} "
            f"{dx},{dy + dh - ch} {dx},{dy + ch}"
        )
        parts.extend([
            f'  <polygon points="{dock_pts}" fill="url(#sig-strip)" stroke="{t["border"]}" stroke-width="1.4" />',
            f'  <line x1="{dx + 28}" y1="{dy}" x2="{dx + 140}" y2="{dy}" stroke="{t["accent"]}" stroke-width="2.5" />',
            f'  <line x1="{dx + dw - 140}" y1="{dy}" x2="{dx + dw - 28}" y2="{dy}" stroke="{t["accent"]}" stroke-width="2.5" />',
            f'  <line x1="{dx + 28}" y1="{dy + dh}" x2="{dx + 140}" y2="{dy + dh}" stroke="{t["secondary"]}" stroke-width="2" />',
            f'  <line x1="{dx + dw - 140}" y1="{dy + dh}" x2="{dx + dw - 28}" y2="{dy + dh}" stroke="{t["secondary"]}" stroke-width="2" />',
            f'  <clipPath id="sig-top-clip"><rect x="{dx + 12}" y="{dy - 1}" width="{dw - 24}" height="3" /></clipPath>',
            '  <g clip-path="url(#sig-top-clip)">',
            f'    <rect x="{dx - 160}" y="{dy - 1}" width="160" height="2.5" fill="url(#sig-pulse)">',
            f'      <animate attributeName="x" values="{dx - 160};{dx + dw}" dur="4.8s" repeatCount="indefinite" />',
            "    </rect>",
            "  </g>",
        ])

        col_w = dw / 6.0
        for sep in range(1, 6):
            sx = dx + sep * col_w
            parts.append(
                f'  <line x1="{sx:.1f}" y1="{dy + 16}" x2="{sx:.1f}" y2="{dy + dh - 16}" stroke="{t["text_secondary"]}" stroke-width="1" stroke-opacity="0.16" />'
            )

        cards = [
            ("CONTRIBUTIONS", format_number(signals["total_contributions"]), "12 months total", True, '<path d="M2 10 L5 6 L8 8 L12 3" fill="none" stroke="COLOR" stroke-width="1.5" stroke-linecap="round" />'),
            ("COMMITS (12M)", format_number(signals["commits_year"]), "authored commits", False, '<circle cx="7" cy="7" r="3" fill="none" stroke="COLOR" stroke-width="1.4" /><line x1="1" y1="7" x2="4" y2="7" stroke="COLOR" stroke-width="1.3" /><line x1="10" y1="7" x2="13" y2="7" stroke="COLOR" stroke-width="1.3" />'),
            ("PULL REQUESTS", format_number(signals["prs_year"]), "opened PRs (12m)", False, '<circle cx="4" cy="3.5" r="1.5" fill="none" stroke="COLOR" stroke-width="1.3" /><circle cx="4" cy="10.5" r="1.5" fill="none" stroke="COLOR" stroke-width="1.3" /><circle cx="10" cy="10.5" r="1.5" fill="none" stroke="COLOR" stroke-width="1.3" /><line x1="4" y1="5" x2="4" y2="9" stroke="COLOR" stroke-width="1.3" /><path d="M4 5 C7 5 10 6 10 9" fill="none" stroke="COLOR" stroke-width="1.3" />'),
            ("ACTIVE DAYS", str(signals["active_days"]), f"max streak {signals['longest_streak']}d", False, '<rect x="2" y="2.5" width="10" height="9.5" rx="2" fill="none" stroke="COLOR" stroke-width="1.3" /><line x1="2" y1="5.5" x2="12" y2="5.5" stroke="COLOR" stroke-width="1.1" />'),
            ("PUBLIC REPOS", str(signals["public_repos"]), "non-fork owned", False, '<rect x="2.5" y="2" width="9" height="10" rx="1.5" fill="none" stroke="COLOR" stroke-width="1.3" /><line x1="5" y1="5" x2="9" y2="5" stroke="COLOR" stroke-width="1.2" /><line x1="5" y1="8" x2="8" y2="8" stroke="COLOR" stroke-width="1.2" />'),
            ("STARS &amp; FOLLOW", f"{signals['stars_total']} · {signals['followers']}", "stars / followers", False, '<polygon points="7,1.5 8.6,5.2 12.5,5.6 9.5,8.2 10.4,12 7,10 3.6,12 4.5,8.2 1.5,5.6 5.4,5.2" fill="none" stroke="COLOR" stroke-width="1.2" />'),
        ]

        for idx, (label, val, sub, highlight, icon_raw) in enumerate(cards):
            cx = dx + idx * col_w + 18
            color = t["accent"] if highlight else t["secondary"]
            icon_svg = icon_raw.replace("COLOR", color)
            if highlight:
                parts.append(f'  <rect x="{dx}" y="{dy + 20}" width="3" height="{dh - 40}" fill="{t["accent"]}" />')
            parts.extend([
                f'  <g transform="translate({cx + col_w - 50:.1f}, {dy + 20})">{icon_svg}</g>',
                f'  <text x="{cx:.1f}" y="{dy + 31}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.8">{label}</text>',
                f'  <text x="{cx:.1f}" y="{dy + 74}" fill="{t["accent"] if highlight else t["text_primary"]}" font-family="{FONT_SANS}" font-size="28" font-weight="700">{esc(val)}</text>',
                f'  <text x="{cx:.1f}" y="{dy + 102}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">{esc(sub)}</text>',
            ])

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
