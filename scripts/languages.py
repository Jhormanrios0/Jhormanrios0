"""Generator for assets/generated/languages-{theme}.svg.

Renders Language Intelligence as a large-format 1200x640 sci-fi telemetry cockpit:
an animated Holographic Orbital Reactor (compass ring, radar sweep, segmented
true-proportion donut, counter-rotating gimbal, orbiting satellites) connected via
PCB data conduits to a composite spectrum ribbon and 8 perceptual LED bars.
"""

from __future__ import annotations

import math
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_bytes, svg_open


def _lang_glyph(name: str, color: str) -> str:
    """Return a crisp 16x16 inline SVG glyph for common GitHub languages."""
    key = name.lower()
    if key == "javascript":
        return (
            f'<rect x="0" y="0" width="16" height="16" rx="3" fill="{color}" />'
            '<text x="8" y="11.5" text-anchor="middle" fill="#0F172A" '
            'font-family="ui-monospace, monospace" font-size="8.6" font-weight="800">JS</text>'
        )
    if key == "typescript":
        return (
            f'<rect x="0" y="0" width="16" height="16" rx="3" fill="{color}" />'
            '<text x="8" y="11.5" text-anchor="middle" fill="#FFFFFF" '
            'font-family="ui-monospace, monospace" font-size="8.6" font-weight="800">TS</text>'
        )
    if key == "python":
        return (
            f'<path d="M8 1.5 C5 1.5 5 3.5 5 5.5 H9 V6.5 H4 C2.5 6.5 2 8 2 9.5 '
            f'C2 11 2.5 12.5 4 12.5 H5.5 V10.5 C5.5 9 6.5 8 8 8 H10.5 '
            f'C11.8 8 12.5 7 12.5 5.5 V3.5 C12.5 2 11 1.5 8 1.5 Z" fill="{color}" />'
            '<path d="M8 14.5 C11 14.5 11 12.5 11 10.5 H7 V9.5 H12 C13.5 9.5 14 8 14 6.5 '
            'C14 5 13.5 3.5 12 3.5 H10.5 V5.5 C10.5 7 9.5 8 8 8 H5.5 '
            'C4.2 8 3.5 9 3.5 10.5 V12.5 C3.5 14 5 14.5 8 14.5 Z" fill="#FACC15" opacity="0.9" />'
        )
    if key == "vue":
        return (
            f'<polygon points="1,2 8,14 15,2 12,2 8,9 4,2" fill="{color}" />'
            '<polygon points="4.5,2 8,8 11.5,2 9.5,2 8,4.6 6.5,2" fill="#1E293B" opacity="0.7" />'
        )
    if key == "html":
        return (
            f'<polygon points="2,1 14,1 13,13 8,15 3,13" fill="{color}" />'
            '<path d="M5 4.5 H11 L10.7 6.5 H6.8 L7 8.5 H10.5 L10 11.5 L8 12.2 L6 11.5 L5.8 9.8" '
            'fill="none" stroke="#FFFFFF" stroke-width="1.2" />'
        )
    if key == "css":
        return (
            f'<polygon points="2,1 14,1 13,13 8,15 3,13" fill="{color}" />'
            '<path d="M11 4.5 H5.3 L5.6 6.5 H10.6 L10.2 10.6 L8 11.5 L5.8 10.6 L5.6 9" '
            'fill="none" stroke="#FFFFFF" stroke-width="1.2" />'
        )
    if "jupyter" in key:
        return (
            f'<ellipse cx="8" cy="8" rx="6.2" ry="3.2" fill="none" stroke="{color}" stroke-width="1.3" />'
            f'<circle cx="8" cy="8" r="2" fill="{color}" />'
            f'<circle cx="3.2" cy="3.2" r="1.3" fill="{color}" />'
            f'<circle cx="12.8" cy="12.8" r="1.3" fill="{color}" />'
        )
    if "sql" in key or key == "plpgsql":
        return (
            f'<ellipse cx="8" cy="4" rx="5.2" ry="2.1" fill="none" stroke="{color}" stroke-width="1.3" />'
            f'<path d="M2.8 4 V12 C2.8 13.1 5.1 14.1 8 14.1 C10.9 14.1 13.2 13.1 13.2 12 V4" '
            f'fill="none" stroke="{color}" stroke-width="1.3" />'
            f'<path d="M2.8 8 C2.8 9.1 5.1 10.1 8 10.1 C10.9 10.1 13.2 9.1 13.2 8" '
            f'fill="none" stroke="{color}" stroke-width="1.1" />'
        )
    if key in ("powershell", "shell", "bash"):
        return (
            f'<rect x="1" y="2" width="14" height="12" rx="2.5" fill="none" stroke="{color}" stroke-width="1.3" />'
            f'<path d="M4.2 6 L7 8.4 L4.2 10.8 M8 10.8 H11.4" fill="none" stroke="{color}" '
            'stroke-width="1.35" stroke-linecap="round" />'
        )
    if key == "c#":
        return (
            f'<rect x="0.5" y="1.5" width="15" height="13" rx="3" fill="{color}" />'
            '<text x="8" y="11" text-anchor="middle" fill="#FFFFFF" '
            'font-family="ui-monospace, monospace" font-size="8" font-weight="800">C#</text>'
        )
    if key == "astro":
        return (
            f'<path d="M8 1.5 L13 13.5 L10.2 13.5 L8 8 L5.8 13.5 L3 13.5 Z" fill="{color}" />'
            f'<circle cx="8" cy="13.5" r="1.5" fill="{color}" />'
        )
    return (
        f'<polygon points="8,1.5 13.8,4.8 13.8,11.2 8,14.5 2.2,11.2 2.2,4.8" '
        f'fill="none" stroke="{color}" stroke-width="1.35" />'
        f'<circle cx="8" cy="8" r="2.2" fill="{color}" />'
    )


def _chamfer_rect(x: int, y: int, w: int, h: int, ch: int) -> str:
    """Return polygon points string for a chamfered rectangle."""
    return (
        f"{x + ch},{y} {x + w - ch},{y} {x + w},{y + ch} "
        f"{x + w},{y + h - ch} {x + w - ch},{y + h} {x + ch},{y + h} "
        f"{x},{y + h - ch} {x},{y + ch}"
    )


def render_languages(
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Language Intelligence SVG as a holographic orbital reactor and LED telemetry matrix."""
    w, h = 1200, 640
    t = theme
    is_light = t.get("name") == "light"
    lang_data = (github_data or {}).get("languages")
    has_data = bool(lang_data and lang_data.get("items"))

    palette = (
        ["#0891B2", "#0284C7", "#059669", "#7C3AED", "#D97706", "#2563EB", "#DB2777", "#64748B"]
        if is_light
        else ["#22D3EE", "#38BDF8", "#34D399", "#A855F7", "#F59E0B", "#3B82F6", "#F472B6", "#94A3B8"]
    )

    well_fill = "#E2E8F0" if is_light else "#0B1626"
    card_bot = "#F8FAFC" if is_light else "#0B1625"
    core_fill = "#FFFFFF" if is_light else "#091220"

    pill_text = (
        f'{lang_data["repo_count"]} REPOS · {format_bytes(lang_data["total_bytes"])} TOTAL'
        if has_data
        else "AWAITING LIVE SYNC"
    )

    rcx, rcy = 265, 336
    sweep_r = 154
    sweep_rad = math.radians(38)
    sx2 = f"{rcx + sweep_r * math.sin(sweep_rad):.1f}"
    sy2 = f"{rcy - sweep_r * math.cos(sweep_rad):.1f}"

    parts = [
        svg_open(
            w,
            h,
            "Language Intelligence — Holographic Orbital Telemetry",
            "Byte-share distribution across own non-fork, non-archived public GitHub repositories rendered as an animated orbital reactor and LED telemetry matrix.",
        ),
        "  <defs>",
        '    <linearGradient id="lang-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="card-bg" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="{"0.98" if is_light else "0.94"}" />',
        f'      <stop offset="100%" stop-color="{card_bot}" stop-opacity="0.98" />',
        "    </linearGradient>",
        '    <radialGradient id="reactor-glow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{"0.12" if is_light else "0.20"}" />',
        f'      <stop offset="55%" stop-color="{t["primary"]}" stop-opacity="{"0.05" if is_light else "0.07"}" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        '    <linearGradient id="radar-sweep" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0" />',
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="{"0.18" if is_light else "0.28"}" />',
        "    </linearGradient>",
        '    <linearGradient id="bar-shimmer" x1="0%" y1="0%" x2="100%" y2="0%">',
        '      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0" />',
        f'      <stop offset="50%" stop-color="#FFFFFF" stop-opacity="{"0.50" if is_light else "0.38"}" />',
        '      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />',
        "    </linearGradient>",
        '    <pattern id="lang-grid" width="40" height="40" patternUnits="userSpaceOnUse">',
        f'      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="{"0.45" if is_light else "0.38"}" />',
        "    </pattern>",
        '    <pattern id="led-mask" width="14" height="8" patternUnits="userSpaceOnUse">',
        f'      <rect x="12" y="0" width="2" height="8" fill="{t["surface_elevated"]}" opacity="0.88" />',
        "    </pattern>",
        "  </defs>",
        "",
        "  <!-- Unified Outer Chassis -->",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#lang-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#lang-grid)" />',
        f'  <ellipse cx="{rcx}" cy="{rcy}" rx="290" ry="250" fill="url(#reactor-glow)">',
        '    <animate attributeName="opacity" values="0.65;1;0.65" dur="5.8s" repeatCount="indefinite" />',
        "  </ellipse>",
        "",
        "  <!-- 4-Corner HUD L-Brackets -->",
        f'  <path d="M 18 44 V 18 H 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} 18 H {w - 18} V 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M 18 {h - 44} V {h - 18} H 44" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} {h - 18} H {w - 18} V {h - 44}" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        "",
        "  <!-- Header -->",
        f'  <text x="36" y="36" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="600" letter-spacing="1.4">CODEBASE TELEMETRY · PUBLIC REPOSITORY VOLUME</text>',
        f'  <text x="36" y="70" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="32" font-weight="700" letter-spacing="-0.4">Language Intelligence</text>',
        f'  <text x="36" y="92" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14.5">Verified byte distribution across own non-fork, non-archived repositories</text>',
        "",
        "  <!-- Header Live Telemetry Pill -->",
        f'  <rect x="868" y="26" width="300" height="38" rx="9" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <circle cx="890" cy="45" r="4.2" fill="{t["accent"]}">',
        '    <animate attributeName="opacity" values="0.35;1;0.35" dur="2.1s" repeatCount="indefinite" />',
        "  </circle>",
        f'  <text x="906" y="49.5" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="0.4">{esc(pill_text)}</text>',
        "",
        "  <!-- Left Zone: Holographic Orbital Reactor Chamber -->",
        f'  <polygon points="{_chamfer_rect(32, 112, 466, 448, 14)}" fill="url(#card-bg)" stroke="{t["border"]}" stroke-width="1.4" />',
        f'  <line x1="54" y1="112" x2="476" y2="112" stroke="{t["accent"]}" stroke-width="1.4" opacity="0.35" />',
        f'  <rect x="54" y="110.5" width="66" height="3" rx="1.5" fill="{t["accent"]}">',
        '    <animate attributeName="x" values="54;410;54" dur="5.6s" repeatCount="indefinite" />',
        "  </rect>",
        f'  <text x="52" y="138" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.2">ORBITAL SPECTRUM CORE</text>',
        f'  <circle cx="368" cy="134" r="3" fill="{t["accent"]}"><animate attributeName="opacity" values="0.3;1;0.3" dur="1.8s" repeatCount="indefinite" /></circle>',
        f'  <text x="478" y="138" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="0.8">LIVE TELEMETRY</text>',
        "",
        "  <!-- Rotating Outer Dashed Halo (r=182) -->",
        f'  <circle cx="{rcx}" cy="{rcy}" r="182" fill="none" stroke="{t["border"]}" stroke-width="1.4" stroke-dasharray="10 14" opacity="0.85">',
        f'    <animateTransform attributeName="transform" type="rotate" from="0 {rcx} {rcy}" to="360 {rcx} {rcy}" dur="48s" repeatCount="indefinite" />',
        "  </circle>",
        "",
        "  <!-- Calibration Compass Ring (r=174, 72 radial ticks) -->",
    ]

    major_ticks: list[str] = []
    minor_ticks: list[str] = []
    for i in range(72):
        ang = math.radians(i * 5 - 90)
        is_major = i % 6 == 0
        r_out = 174
        r_in = 166 if is_major else 170
        x1 = f"{rcx + r_in * math.cos(ang):.1f}"
        y1 = f"{rcy + r_in * math.sin(ang):.1f}"
        x2 = f"{rcx + r_out * math.cos(ang):.1f}"
        y2 = f"{rcy + r_out * math.sin(ang):.1f}"
        (major_ticks if is_major else minor_ticks).append(f"M{x1},{y1}L{x2},{y2}")

    parts.extend([
        f'  <path d="{" ".join(minor_ticks)}" fill="none" stroke="{t["border"]}" stroke-width="1" opacity="0.8" />',
        f'  <path d="{" ".join(major_ticks)}" fill="none" stroke="{t["accent"]}" stroke-width="1.5" opacity="0.72" />',
        "",
        "  <!-- Continuous Radar Sweep Sector -->",
        "  <g>",
        f'    <path d="M {rcx} {rcy} L {rcx} {rcy - sweep_r} A {sweep_r} {sweep_r} 0 0 1 {sx2} {sy2} Z" fill="url(#radar-sweep)" />',
        f'    <animateTransform attributeName="transform" type="rotate" from="0 {rcx} {rcy}" to="360 {rcx} {rcy}" dur="9s" repeatCount="indefinite" />',
        "  </g>",
        "",
        "  <!-- Segmented Donut Track -->",
        f'  <circle cx="{rcx}" cy="{rcy}" r="134" fill="none" stroke="{t["surface_elevated"]}" stroke-width="22" />',
    ])

    conduit_lines: list[str] = []
    for c_idx, cy in enumerate((216, 336, 456)):
        c_color = t["accent"] if c_idx % 2 == 0 else t["secondary"]
        dur = f"{2.2 + c_idx * 0.3:.1f}"
        begin = f"{c_idx * 0.45:.2f}"
        conduit_lines.extend([
            f'  <line x1="498" y1="{cy}" x2="526" y2="{cy}" stroke="{t["border"]}" stroke-width="2.2" />',
            f'  <line x1="498" y1="{cy}" x2="526" y2="{cy}" stroke="{c_color}" stroke-width="1.4" opacity="0.55" />',
            f'  <circle cx="498" cy="{cy}" r="2.6" fill="{c_color}"><animate attributeName="cx" values="498;526" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" /><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="{dur}s" begin="{begin}s" repeatCount="indefinite" /></circle>',
        ])

    if not has_data:
        parts.extend([
            "  <!-- Counter-Rotating Inner Gimbal Ring -->",
            f'  <circle cx="{rcx}" cy="{rcy}" r="102" fill="none" stroke="{t["accent"]}" stroke-width="2.2" stroke-dasharray="38 16 12 16" opacity="0.6">',
            f'    <animateTransform attributeName="transform" type="rotate" from="360 {rcx} {rcy}" to="0 {rcx} {rcy}" dur="22s" repeatCount="indefinite" />',
            "  </circle>",
            "  <!-- Center Core Readout Shield -->",
            f'  <circle cx="{rcx}" cy="{rcy}" r="82" fill="{core_fill}" stroke="{t["border"]}" stroke-width="1.4" />',
            f'  <circle cx="{rcx}" cy="{rcy}" r="74" fill="none" stroke="{t["accent"]}" stroke-width="1" stroke-dasharray="4 6" opacity="0.45" />',
            f'  <text x="{rcx}" y="316" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.4">STATUS</text>',
            f'  <text x="{rcx}" y="346" text-anchor="middle" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="20" font-weight="700">SYNC PENDING</text>',
            f'  <text x="{rcx}" y="370" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">NO API DATA YET</text>',
            f'  <text x="52" y="544" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10">DONUT: LINEAR SHARE</text>',
            f'  <text x="478" y="544" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10">BARS: √ PERCEPTUAL SCALE</text>',
            "",
            "  <!-- Central PCB Data Conduit -->",
            *conduit_lines,
            "",
            "  <!-- Right Zone: Awaiting Sync Notice -->",
            f'  <polygon points="{_chamfer_rect(526, 112, 642, 448, 14)}" fill="url(#card-bg)" stroke="{t["border"]}" stroke-width="1.4" />',
            f'  <rect x="556" y="218" width="582" height="236" rx="12" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
            f'  <text x="847" y="324" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="15" font-weight="700" letter-spacing="1.0">AWAITING LIVE REPOSITORY LANGUAGE DATA</text>',
            f'  <text x="847" y="354" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">Byte distribution is computed from public GitHub API data only (never estimated).</text>',
        ])
    else:
        items = lang_data["items"][:8]
        total_bytes = int(lang_data["total_bytes"])
        donut_r = 134
        circumference = 2.0 * math.pi * donut_r
        min_arc = 7.0

        raw_arcs = [(float(it["share"]) / 100.0) * circumference for it in items]
        extra = 0.0
        arcs: list[float] = []
        for a in raw_arcs:
            if a < min_arc:
                extra += min_arc - a
                arcs.append(min_arc)
            else:
                arcs.append(a)
        arcs[0] = max(min_arc, arcs[0] - extra)
        arc_sum = sum(arcs)
        if abs(arc_sum - circumference) > 0.01:
            arcs[0] += circumference - arc_sum

        parts.extend([
            "  <!-- Segmented True-Proportion Data Donut -->",
            f'  <g transform="rotate(-90 {rcx} {rcy})">',
        ])
        offset = 0.0
        for idx, item in enumerate(items):
            color = palette[idx % len(palette)]
            seg_len = arcs[idx]
            drawn = max(3.5, seg_len - 3.0)
            rem = circumference - drawn
            if idx == 0:
                parts.extend([
                    f'    <circle cx="{rcx}" cy="{rcy}" r="{donut_r}" fill="none" stroke="{color}" stroke-width="22" stroke-dasharray="0 {circumference:.2f}" stroke-dashoffset="{-offset:.2f}">',
                    f'      <animate attributeName="stroke-dasharray" from="0 {circumference:.2f}" to="{drawn:.2f} {rem:.2f}" dur="1.0s" begin="0s" fill="freeze" calcMode="spline" keySplines="0.22 1 0.36 1" />',
                    "    </circle>",
                ])
            else:
                delay = idx * 0.10
                total_dur = 1.0 + delay
                t_start = delay / total_dur
                parts.extend([
                    f'    <circle cx="{rcx}" cy="{rcy}" r="{donut_r}" fill="none" stroke="{color}" stroke-width="22" stroke-dasharray="0 {circumference:.2f}" stroke-dashoffset="{-offset:.2f}">',
                    f'      <animate attributeName="stroke-dasharray" values="0 {circumference:.2f};0 {circumference:.2f};{drawn:.2f} {rem:.2f}" keyTimes="0;{t_start:.3f};1" dur="{total_dur:.2f}s" begin="0s" fill="freeze" />',
                    "    </circle>",
                ])
            offset += seg_len
        parts.append("  </g>")

        parts.extend([
            "",
            "  <!-- Counter-Rotating Inner Gimbal Ring -->",
            f'  <circle cx="{rcx}" cy="{rcy}" r="102" fill="none" stroke="{t["accent"]}" stroke-width="2.2" stroke-dasharray="38 16 12 16" opacity="0.7">',
            f'    <animateTransform attributeName="transform" type="rotate" from="360 {rcx} {rcy}" to="0 {rcx} {rcy}" dur="22s" repeatCount="indefinite" />',
            "  </circle>",
            "",
            "  <!-- Orbiting Language Satellite Beacons -->",
        ])

        sat_durs = (14, 19, 25, 31)
        for s in range(min(4, len(items))):
            sat_color = palette[s % len(palette)]
            start_ang = s * 90
            sat_dur = sat_durs[s]
            parts.extend([
                "  <g>",
                f'    <path d="M {rcx - 24} {rcy - 162.2:.1f} A 164 164 0 0 1 {rcx} {rcy - 164}" fill="none" stroke="{sat_color}" stroke-width="1.6" stroke-linecap="round" opacity="0.55" />',
                f'    <circle cx="{rcx}" cy="{rcy - 164}" r="6.5" fill="none" stroke="{sat_color}" stroke-width="1" opacity="0.45" />',
                f'    <circle cx="{rcx}" cy="{rcy - 164}" r="3.6" fill="{sat_color}" />',
                f'    <animateTransform attributeName="transform" type="rotate" from="{start_ang} {rcx} {rcy}" to="{start_ang + 360} {rcx} {rcy}" dur="{sat_dur}s" repeatCount="indefinite" />',
                "  </g>",
            ])

        top_item = items[0]
        top_color = palette[0]
        parts.extend([
            "",
            "  <!-- Center Core Readout Shield -->",
            f'  <circle cx="{rcx}" cy="{rcy}" r="82" fill="{core_fill}" stroke="{t["border"]}" stroke-width="1.4" />',
            f'  <circle cx="{rcx}" cy="{rcy}" r="74" fill="none" stroke="{t["accent"]}" stroke-width="1" stroke-dasharray="4 6" opacity="0.45" />',
            f'  <text x="{rcx}" y="302" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.4">DOMINANT</text>',
            f'  <text x="{rcx}" y="339" text-anchor="middle" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="34" font-weight="700">{float(top_item["share"]):.1f}%</text>',
            f'  <text x="{rcx}" y="361" text-anchor="middle" fill="{top_color}" font-family="{FONT_SANS}" font-size="14" font-weight="700">{esc(top_item["name"])}</text>',
            f'  <text x="{rcx}" y="381" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">{esc(format_bytes(total_bytes))} · {len(items)} LANGS</text>',
            f'  <text x="52" y="544" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10">DONUT: LINEAR SHARE</text>',
            f'  <text x="478" y="544" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10">BARS: √ PERCEPTUAL SCALE</text>',
            "",
            "  <!-- Central PCB Data Conduit -->",
            *conduit_lines,
            "",
            "  <!-- Right Zone: Animated Language Telemetry Matrix -->",
            f'  <polygon points="{_chamfer_rect(526, 112, 642, 448, 14)}" fill="url(#card-bg)" stroke="{t["border"]}" stroke-width="1.4" />',
            f'  <line x1="548" y1="112" x2="1146" y2="112" stroke="{t["secondary"]}" stroke-width="1.4" opacity="0.35" />',
            f'  <rect x="548" y="110.5" width="66" height="3" rx="1.5" fill="{t["secondary"]}">',
            '    <animate attributeName="x" values="548;1080;548" dur="6.2s" repeatCount="indefinite" />',
            "  </rect>",
        ])

        rib_w = 602.0
        raw_rib = [(float(it["share"]) / 100.0) * rib_w for it in items]
        rib_extra = 0.0
        rib_segs: list[float] = []
        for sw in raw_rib:
            if sw < 4.0:
                rib_extra += 4.0 - sw
                rib_segs.append(4.0)
            else:
                rib_segs.append(sw)
        rib_segs[0] = max(4.0, rib_segs[0] - rib_extra)
        rib_sum = sum(rib_segs)
        if abs(rib_sum - rib_w) > 0.01:
            rib_segs[0] += rib_w - rib_sum

        parts.extend([
            "",
            "  <!-- Composite Linear Spectrum Ribbon -->",
            '  <clipPath id="ribbon-clip"><rect x="546" y="128" width="602" height="14" rx="7" /></clipPath>',
            f'  <rect x="546" y="128" width="602" height="14" rx="7" fill="{well_fill}" />',
            '  <g clip-path="url(#ribbon-clip)">',
        ])
        rx_cursor = 546.0
        for idx, item in enumerate(items):
            seg_w = rib_segs[idx]
            color = palette[idx % len(palette)]
            parts.append(f'    <rect x="{rx_cursor:.1f}" y="128" width="{seg_w:.1f}" height="14" fill="{color}" />')
            rx_cursor += seg_w
        parts.extend([
            '    <rect x="456" y="128" width="90" height="14" fill="url(#bar-shimmer)">',
            '      <animate attributeName="x" values="456;1150" dur="3.8s" repeatCount="indefinite" />',
            "    </rect>",
            "  </g>",
        ])

        bar_max_w = 516.0
        for idx, item in enumerate(items):
            ry = 154 + idx * 49
            color = palette[idx % len(palette)]
            rank_str = f"{idx + 1:02d}"
            share = float(item["share"])
            fill_w = min(bar_max_w, max(18.0, math.sqrt(max(0.0, share) / 100.0) * bar_max_w))
            delay = f"{idx * 0.09:.2f}"
            shim_delay = f"{1.0 + idx * 0.35:.2f}"
            glyph = _lang_glyph(str(item["name"]), color)

            parts.extend([
                "",
                f'  <!-- Row {rank_str}: {esc(item["name"])} -->',
                f'  <clipPath id="bar-clip-{idx}"><rect x="620" y="{ry + 28}" width="{fill_w:.1f}" height="8" rx="4" /></clipPath>',
                f'  <rect x="546" y="{ry}" width="602" height="42" rx="8" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1" />',
                f'  <rect x="546" y="{ry + 8}" width="3" height="26" rx="1.5" fill="{color}" />',
                f'  <rect x="556" y="{ry + 10}" width="26" height="22" rx="5" fill="{well_fill}" stroke="{color}" stroke-width="0.9" stroke-opacity="0.65" />',
                f'  <text x="569" y="{ry + 25}" text-anchor="middle" fill="{color}" font-family="{FONT_MONO}" font-size="11" font-weight="700">{rank_str}</text>',
                f'  <rect x="589" y="{ry + 10}" width="22" height="22" rx="5" fill="{well_fill}" stroke="{t["border"]}" stroke-width="0.7" />',
                f'  <g transform="translate(592, {ry + 13})">{glyph}</g>',
                f'  <text x="620" y="{ry + 20}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="14" font-weight="700">{esc(item["name"])}</text>',
                f'  <text x="1136" y="{ry + 20}" text-anchor="end" font-family="{FONT_MONO}" font-size="12.5"><tspan fill="{color}" font-weight="700">{share:.1f}%</tspan> <tspan fill="{t["text_secondary"]}">· {esc(format_bytes(int(item["bytes"])))}</tspan></text>',
                f'  <rect x="620" y="{ry + 28}" width="{bar_max_w:.0f}" height="8" rx="4" fill="{well_fill}" />',
                f'  <g clip-path="url(#bar-clip-{idx})">',
                f'    <rect x="620" y="{ry + 28}" width="0" height="8" rx="4" fill="{color}">',
                f'      <animate attributeName="width" from="0" to="{fill_w:.1f}" dur="1.05s" begin="{delay}s" fill="freeze" calcMode="spline" keySplines="0.22 1 0.36 1" />',
                "    </rect>",
                f'    <rect x="560" y="{ry + 28}" width="56" height="8" fill="url(#bar-shimmer)">',
                f'      <animate attributeName="x" values="560;1140" dur="3.4s" begin="{shim_delay}s" repeatCount="indefinite" />',
                "    </rect>",
                "  </g>",
                f'  <rect x="620" y="{ry + 28}" width="{bar_max_w:.0f}" height="8" rx="4" fill="url(#led-mask)" />',
            ])

    dock_text = (
        f'ANALYZED {lang_data["repo_count"]} PUBLIC REPOS · {format_bytes(int(lang_data["total_bytes"]))} TOTAL · FILTER: OWN / NON-FORK / NON-ARCHIVED'
        if has_data
        else "PUBLIC REPOSITORY FILTER: OWN / NON-FORK / NON-ARCHIVED · ZERO ESTIMATED STATS"
    )
    parts.extend([
        "",
        "  <!-- Bottom Chamfered Telemetry Dock -->",
        f'  <polygon points="{_chamfer_rect(32, 576, 1136, 44, 9)}" fill="url(#card-bg)" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <rect x="32" y="585" width="4" height="26" fill="{t["accent"]}" />',
        f'  <text x="52" y="602" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">{esc(dock_text)}</text>',
        f'  <circle cx="882" cy="598" r="3" fill="{t["accent"]}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" /></circle>',
        f'  <text x="1148" y="602" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">BYTE SHARE ≠ SKILL LEVEL · ZERO-JS SVG</text>',
        "</svg>",
    ])
    return "\n".join(parts) + "\n"
