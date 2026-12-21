"""Generator for assets/generated/hero-{theme}.svg."""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def render_hero(
    profile: dict[str, Any],
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render an elevated Developer Universe Hero SVG matching the sci-fi HUD palette."""
    w, h = 1200, 350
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

    # Synchronized 10s typewriter cycle:
    # 0.00-0.22: type line 1 | 0.23-0.46: type line 2 | 0.47-0.70: type line 3
    # 0.70-0.86: hold all 3  | 0.86-0.96: erase all 3 | 0.96-1.00: pause
    dur = "10s"

    parts = [
        svg_open(
            w,
            h,
            f"{profile['name']} — {profile['title']}",
            f"Developer Universe identity card for {profile['name']}: {specialties}.",
        ),
        "  <defs>",
        '    <linearGradient id="hero-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="hero-accent" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["primary"]}" />',
        f'      <stop offset="50%" stop-color="{t["secondary"]}" />',
        f'      <stop offset="100%" stop-color="{t["accent"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="term-bg" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="0.90" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0.98" />',
        "    </linearGradient>",
        '    <radialGradient id="hero-glow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.16" />',
        f'      <stop offset="65%" stop-color="{t["primary"]}" stop-opacity="0.05" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        '    <pattern id="hero-grid" width="36" height="36" patternUnits="userSpaceOnUse">',
        f'      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="0.45" />',
        "    </pattern>",
        '    <clipPath id="type-line-1">',
        '      <rect x="20" y="74" width="0" height="24">',
        f'        <animate attributeName="width" values="0;330;330;330;0;0" keyTimes="0;0.22;0.70;0.86;0.96;1" dur="{dur}" repeatCount="indefinite" />',
        "      </rect>",
        "    </clipPath>",
        '    <clipPath id="type-line-2">',
        '      <rect x="20" y="132" width="0" height="24">',
        f'        <animate attributeName="width" values="0;0;365;365;0;0" keyTimes="0;0.23;0.46;0.86;0.96;1" dur="{dur}" repeatCount="indefinite" />',
        "      </rect>",
        "    </clipPath>",
        '    <clipPath id="type-line-3">',
        '      <rect x="20" y="190" width="0" height="24">',
        f'        <animate attributeName="width" values="0;0;345;345;0;0" keyTimes="0;0.47;0.70;0.86;0.96;1" dur="{dur}" repeatCount="indefinite" />',
        "      </rect>",
        "    </clipPath>",
        "  </defs>",
        "",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#hero-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#hero-grid)" />',
        '  <circle cx="940" cy="175" r="240" fill="url(#hero-glow)">',
        '    <animate attributeName="r" values="215;250;215" dur="6s" repeatCount="indefinite" />',
        "  </circle>",
        "",
        "  <!-- Subtle Circuit Traces -->",
        f'  <path d="M 114 72 H 684 L 716 104 H 734" fill="none" stroke="{t["secondary"]}" stroke-width="1" opacity="0.28" />',
        f'  <path d="M 526 296 H 684 L 716 264 H 734" fill="none" stroke="{t["secondary"]}" stroke-width="1" opacity="0.28" />',
        f'  <circle cx="716" cy="104" r="2.5" fill="{t["accent"]}" opacity="0.85" />',
        f'  <circle cx="716" cy="264" r="2.5" fill="{t["secondary"]}" opacity="0.85" />',
        "",
        "  <!-- Unified Cyan/Blue HUD Corner Brackets -->",
        f'  <path d="M 18 42 V 18 H 42" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M {w - 42} 18 H {w - 18} V 42" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M 18 {h - 42} V {h - 18} H 42" fill="none" stroke="{t["secondary"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M {w - 42} {h - 18} H {w - 18} V {h - 42}" fill="none" stroke="{t["secondary"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        "",
        "  <!-- Monogram Emblem with Orbital Ring -->",
        '  <g transform="translate(54, 44)">',
        f'    <circle cx="28" cy="28" r="31" fill="none" stroke="{t["accent"]}" stroke-width="1" stroke-dasharray="6 8" opacity="0.65">',
        '      <animateTransform attributeName="transform" type="rotate" from="0 28 28" to="360 28 28" dur="18s" repeatCount="indefinite" />',
        "    </circle>",
        f'    <rect x="2" y="2" width="52" height="52" rx="14" fill="{t["surface_elevated"]}" stroke="url(#hero-accent)" stroke-width="1.8" />',
        f'    <text x="28" y="35" text-anchor="middle" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="21" font-weight="700">{esc(profile["monogram"])}</text>',
        "  </g>",
        "",
        "  <!-- Identity -->",
        f'  <text x="128" y="66" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="1.4">DEVELOPER UNIVERSE · @{esc(profile["username"])}</text>',
        f'  <text x="128" y="92" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">{esc(profile["location"])}</text>',
        "",
        f'  <text x="54" y="156" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="50" font-weight="700" letter-spacing="-0.8">{esc(profile["name"])}</text>',
        f'  <rect x="54" y="168" width="128" height="3" rx="1.5" fill="url(#hero-accent)" />',
        f'  <text x="54" y="202" fill="{t["secondary"]}" font-family="{FONT_SANS}" font-size="22" font-weight="600">{esc(profile["title"])}</text>',
        f'  <text x="54" y="228" fill="{t["accent"]}" font-family="{FONT_SANS}" font-size="15.5" font-weight="500">{esc(specialties)}</text>',
        f'  <text x="54" y="256" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14.5">{esc(profile["tagline"])}</text>',
        "",
        "  <!-- Chamfered HUD Status Bar -->",
        '  <g transform="translate(54, 278)">',
        f'    <polygon points="8,0 462,0 470,8 470,26 462,34 8,34 0,26 0,8" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'    <rect x="0" y="7" width="3" height="20" fill="{t["accent"]}" />',
        f'    <circle cx="20" cy="17" r="4" fill="{t["accent"]}">',
        '      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" />',
        "    </circle>",
        f'    <text x="34" y="21" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="12.5">{esc(status_text)}</text>',
        "  </g>",
        "",
        "  <!-- Right Chamfered Typewriter Terminal HUD -->",
        '  <g transform="translate(734, 40)">',
        f'    <polygon points="12,0 404,0 416,12 416,258 404,270 12,270 0,258 0,12" fill="url(#term-bg)" stroke="{t["border"]}" stroke-width="1.4" />',
        f'    <line x1="28" y1="0" x2="128" y2="0" stroke="{t["accent"]}" stroke-width="2.5" />',
        f'    <line x1="288" y1="0" x2="388" y2="0" stroke="{t["accent"]}" stroke-width="2.5" />',
        f'    <line x1="28" y1="270" x2="128" y2="270" stroke="{t["secondary"]}" stroke-width="2" />',
        f'    <line x1="288" y1="270" x2="388" y2="270" stroke="{t["secondary"]}" stroke-width="2" />',
        f'    <line x1="0" y1="38" x2="416" y2="38" stroke="{t["border"]}" stroke-width="1" />',
        f'    <circle cx="22" cy="19" r="4" fill="{t["primary"]}" />',
        f'    <circle cx="36" cy="19" r="4" fill="{t["secondary"]}" />',
        f'    <circle cx="50" cy="19" r="4" fill="{t["accent"]}" />',
        f'    <text x="70" y="23" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">developer-universe.ps1</text>',
        f'    <rect x="346" y="10" width="52" height="18" rx="4" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="372" y="22.5" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="10">main</text>',
        "",
        "    <!-- Line 1 -->",
        f'    <text x="20" y="68" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">$ whoami</text>',
        '    <g clip-path="url(#type-line-1)">',
        f'      <text x="20" y="92" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="13"><tspan fill="{t["accent"]}">&gt;</tspan> {esc(profile["title"])} · Web &amp; Systems</text>',
        "    </g>",
        "",
        "    <!-- Line 2 -->",
        f'    <text x="20" y="126" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">$ core --domains</text>',
        '    <g clip-path="url(#type-line-2)">',
        f'      <text x="20" y="150" fill="{t["secondary"]}" font-family="{FONT_MONO}" font-size="13"><tspan fill="{t["primary"]}">&gt;</tspan> Frontend · SharePoint · APIs · PowerShell</text>',
        "    </g>",
        "",
        "    <!-- Line 3 -->",
        f'    <text x="20" y="184" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">$ engineering --mode</text>',
        '    <g clip-path="url(#type-line-3)">',
        f'      <text x="20" y="208" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="13">&gt; Analyze · Automate · Validate · Ship</text>',
        "    </g>",
        "",
        "    <!-- Synchronized Typing Cursor -->",
        f'    <rect x="20" y="80" width="8" height="14" rx="1.5" fill="{t["accent"]}">',
        f'      <animate attributeName="x" values="20;282;20;368;20;342;342;20;20" keyTimes="0;0.22;0.23;0.46;0.47;0.70;0.86;0.96;1" dur="{dur}" repeatCount="indefinite" />',
        f'      <animate attributeName="y" values="80;80;138;138;196;196;196;80;80" keyTimes="0;0.22;0.23;0.46;0.47;0.70;0.86;0.96;1" dur="{dur}" repeatCount="indefinite" />',
        '      <animate attributeName="opacity" values="1;0;1" dur="0.75s" repeatCount="indefinite" />',
        "    </rect>",
        "",
        f'    <line x1="0" y1="234" x2="416" y2="234" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="20" y="254" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">status: online · adaptive theme · zero-js svg</text>',
        "  </g>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"
