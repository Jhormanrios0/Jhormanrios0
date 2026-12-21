"""Generator for assets/generated/hero-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def render_hero(
    profile: dict[str, Any],
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render the Developer Identity Hero SVG for a given theme."""
    w, h = 1200, 340
    t = theme
    specialties = " · ".join(profile["specialties"])

    signals = (github_data or {}).get("signals")
    if signals:
        status_text = (
            f"{profile['location'].lower()} · {format_number(signals['total_contributions'])} "
            f"contributions (12m) · {signals['public_repos']} public repos"
        )
    else:
        status_text = f"{profile['location'].lower()} · web engineering · automation"

    parts = [
        svg_open(
            w,
            h,
            f"{profile['name']} — {profile['title']}",
            f"Developer Universe identity card for {profile['name']}: {specialties}.",
        ),
        "  <defs>",
        f'    <linearGradient id="hero-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="55%" stop-color="{t["surface"]}" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="hero-accent" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["primary"]}" />',
        f'      <stop offset="50%" stop-color="{t["accent"]}" />',
        f'      <stop offset="100%" stop-color="{t["purple"]}" />',
        "    </linearGradient>",
        '    <radialGradient id="hero-glow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.16" />',
        f'      <stop offset="65%" stop-color="{t["primary"]}" stop-opacity="0.05" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        '    <pattern id="hero-grid" width="36" height="36" patternUnits="userSpaceOnUse">',
        f'      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{t["grid"]}" stroke-width="1" stroke-opacity="0.7" />',
        "    </pattern>",
        "  </defs>",
        "",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#hero-bg)" stroke="{t["border"]}" stroke-width="2" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#hero-grid)" />',
        '  <circle cx="960" cy="170" r="230" fill="url(#hero-glow)">',
        '    <animate attributeName="r" values="210;245;210" dur="6s" repeatCount="indefinite" />',
        "  </circle>",
        "",
        "  <!-- Monogram Badge -->",
        '  <g transform="translate(54, 48)">',
        f'    <rect x="0" y="0" width="56" height="56" rx="14" fill="{t["surface_elevated"]}" stroke="url(#hero-accent)" stroke-width="2" />',
        f'    <text x="28" y="36" text-anchor="middle" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="22" font-weight="700">{esc(profile["monogram"])}</text>',
        "  </g>",
        "",
        "  <!-- Identity -->",
        f'  <text x="128" y="72" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="13" font-weight="600" letter-spacing="1.2">DEVELOPER UNIVERSE · @{esc(profile["username"])}</text>',
        f'  <text x="128" y="102" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14">{esc(profile["location"])}</text>',
        "",
        f'  <text x="54" y="158" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="48" font-weight="700" letter-spacing="-0.8">{esc(profile["name"])}</text>',
        f'  <text x="54" y="196" fill="{t["secondary"]}" font-family="{FONT_SANS}" font-size="22" font-weight="600">{esc(profile["title"])}</text>',
        f'  <text x="54" y="222" fill="{t["accent"]}" font-family="{FONT_SANS}" font-size="16" font-weight="500">{esc(specialties)}</text>',
        f'  <text x="54" y="250" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14.5">{esc(profile["tagline"])}</text>',
        "",
        "  <!-- Status Pill -->",
        '  <g transform="translate(54, 272)">',
        f'    <rect x="0" y="0" width="460" height="34" rx="17" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'    <circle cx="18" cy="17" r="4.5" fill="{t["success"]}">',
        '      <animate attributeName="opacity" values="1;0.35;1" dur="2.2s" repeatCount="indefinite" />',
        "    </circle>",
        f'    <text x="32" y="21" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="12.5">{esc(status_text)}</text>',
        "  </g>",
        "",
        "  <!-- Right Telemetry Terminal Card -->",
        '  <g transform="translate(744, 48)">',
        f'    <rect x="0" y="0" width="402" height="244" rx="14" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5" />',
        f'    <circle cx="20" cy="19" r="4.5" fill="{t["primary"]}" />',
        f'    <circle cx="35" cy="19" r="4.5" fill="{t["accent"]}" />',
        f'    <circle cx="50" cy="19" r="4.5" fill="{t["purple"]}" />',
        f'    <text x="382" y="23" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">workspace.config.json</text>',
        f'    <line x1="0" y1="38" x2="402" y2="38" stroke="{t["border"]}" stroke-width="1" />',
        "",
        f'    <text x="20" y="68" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="13">$ whoami</text>',
        f'    <text x="20" y="92" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="13"><tspan fill="{t["accent"]}">&gt;</tspan> {esc(profile["title"])} · Web &amp; Systems</text>',
        "",
        f'    <text x="20" y="126" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="13">$ core --domains</text>',
        f'    <text x="20" y="150" fill="{t["secondary"]}" font-family="{FONT_MONO}" font-size="13"><tspan fill="{t["primary"]}">&gt;</tspan> Frontend · SharePoint · APIs · PowerShell</text>',
        "",
        f'    <text x="20" y="184" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="13">$ engineering --mode</text>',
        f'    <text x="20" y="208" fill="{t["success"]}" font-family="{FONT_MONO}" font-size="13">&gt; Analyze · Automate · Validate · Ship</text>',
        f'    <rect x="342" y="196" width="8" height="14" rx="1.5" fill="{t["accent"]}">',
        '      <animate attributeName="opacity" values="1;0;1" dur="1.1s" repeatCount="indefinite" />',
        "    </rect>",
        "  </g>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"
