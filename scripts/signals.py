"""Generator for assets/generated/developer-signals-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def render_signals(
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Developer Signals SVG card with verified GitHub metrics."""
    w, h = 1200, 250
    t = theme
    signals = (github_data or {}).get("signals")
    fetched_at = (github_data or {}).get("fetched_at", "Awaiting GitHub API sync")

    parts = [
        svg_open(
            w,
            h,
            "Developer Signals — GitHub Telemetry",
            "Verified GitHub activity and repository signals differentiating 12-month and historical metrics.",
        ),
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="16" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <text x="40" y="44" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="20" font-weight="700">Developer Signals</text>',
        f'  <text x="1160" y="44" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">public telemetry · {esc(fetched_at)}</text>',
    ]

    if not signals:
        parts.extend([
            f'  <rect x="40" y="72" width="1120" height="136" rx="12" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
            f'  <text x="600" y="130" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="14" font-weight="700">AWAITING LIVE GITHUB SIGNALS</text>',
            f'  <text x="600" y="158" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">No simulated numbers are displayed. Metrics populate automatically via GitHub Actions.</text>',
        ])
    else:
        cards = [
            ("CONTRIBUTIONS (12M)", format_number(signals["total_contributions"]), "Last 12 months", t["accent"]),
            ("COMMITS (12M)", format_number(signals["commits_year"]), "Authored commits", t["secondary"]),
            ("PULL REQUESTS (12M)", format_number(signals["prs_year"]), "Opened PRs", t["purple"]),
            ("ACTIVE DAYS (12M)", str(signals["active_days"]), f"Streak: {signals['longest_streak']}d max", t["success"]),
            ("PUBLIC REPOSITORIES", str(signals["public_repos"]), "Non-fork owned", t["primary"]),
            ("STARS &amp; FOLLOWERS", f"{signals['stars_total']} ★ · {signals['followers']}", "Historical total", t["accent"]),
        ]
        card_w, card_h = 176, 134
        gap = 12
        start_x = 40
        for idx, (label, val, sub, color) in enumerate(cards):
            cx = start_x + idx * (card_w + gap)
            parts.extend([
                f'  <rect x="{cx}" y="72" width="{card_w}" height="{card_h}" rx="12" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
                f'  <rect x="{cx}" y="72" width="{card_w}" height="4" rx="2" fill="{color}" />',
                f'  <text x="{cx + 14}" y="104" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600">{label}</text>',
                f'  <text x="{cx + 14}" y="148" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="26" font-weight="700">{esc(val)}</text>',
                f'  <text x="{cx + 14}" y="184" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="12">{esc(sub)}</text>',
            ])

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
