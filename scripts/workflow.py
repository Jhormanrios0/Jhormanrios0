"""Generator for assets/generated/workflow-{theme}.svg.

Renders Engineering Workflow as a large-format 1200x590 animated closed-loop
delivery circuit: 2x3 chamfered stage modules with bespoke animated vector icons,
sequential spotlight wave, inter-stage chevron bridges, central S-bus handoff
switchboard, cumulative phase LEDs, and a principles feedback dock.
"""

from __future__ import annotations

from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, svg_open

_STAGE_CHIPS: dict[str, list[str]] = {
    "01": ["Dependencies", "Risk Analysis"],
    "02": ["Data Models", "API Contracts"],
    "03": ["Reusable UI", "Clean Separation"],
    "04": ["CI/CD Pipelines", "Auto Backups"],
    "05": ["SHA Pinning", "Visual QA"],
    "06": ["Documentation", "Iterative Refactor"],
}


def _chamfer_rect(x: int, y: int, w: int, h: int, ch: int) -> str:
    """Return polygon points string for a chamfered rectangle."""
    return (
        f"{x + ch},{y} {x + w - ch},{y} {x + w},{y + ch} "
        f"{x + w},{y + h - ch} {x + w - ch},{y + h} {x + ch},{y + h} "
        f"{x},{y + h - ch} {x},{y + ch}"
    )


def _stage_icon(stage_id: str, color: str) -> str:
    """Return an animated 32x32 inline SVG vector glyph for a workflow stage."""
    if stage_id == "01":
        return (
            f'<circle cx="16" cy="16" r="12" fill="none" stroke="{color}" stroke-width="1.3" stroke-dasharray="4 3" opacity="0.75">'
            '<animateTransform attributeName="transform" type="rotate" from="0 16 16" to="360 16 16" dur="14s" repeatCount="indefinite" />'
            "</circle>"
            f'<circle cx="14.5" cy="14.5" r="6" fill="none" stroke="{color}" stroke-width="1.8" />'
            f'<line x1="19" y1="19" x2="24" y2="24" stroke="{color}" stroke-width="2" stroke-linecap="round" />'
            f'<circle cx="14.5" cy="14.5" r="2" fill="{color}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" /></circle>'
        )
    if stage_id == "02":
        return (
            f'<polygon points="16,4 27,10.5 27,21.5 16,28 5,21.5 5,10.5" fill="none" stroke="{color}" stroke-width="1.5" stroke-linejoin="round" />'
            f'<path d="M 5 10.5 L 16 16.5 L 27 10.5 M 16 16.5 V 28" fill="none" stroke="{color}" stroke-width="1.2" opacity="0.85" />'
            f'<circle cx="16" cy="16.5" r="2.2" fill="{color}"><animate attributeName="opacity" values="0.4;1;0.4" dur="2.4s" repeatCount="indefinite" /></circle>'
            f'<circle cx="16" cy="4" r="1.8" fill="{color}" />'
            f'<circle cx="27" cy="21.5" r="1.8" fill="{color}" />'
            f'<circle cx="5" cy="21.5" r="1.8" fill="{color}" />'
        )
    if stage_id == "03":
        return (
            f'<path d="M 11 9 L 4.5 16 L 11 23" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />'
            f'<path d="M 21 9 L 27.5 16 L 21 23" fill="none" stroke="{color}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />'
            f'<line x1="18.2" y1="8" x2="13.8" y2="24" stroke="{color}" stroke-width="1.8" stroke-linecap="round"><animate attributeName="opacity" values="0.4;1;0.4" dur="2s" repeatCount="indefinite" /></line>'
        )
    if stage_id == "04":
        return (
            "<g>"
            f'<circle cx="16" cy="16" r="8.5" fill="none" stroke="{color}" stroke-width="3.2" stroke-dasharray="3.2 3.5" />'
            f'<circle cx="16" cy="16" r="6" fill="none" stroke="{color}" stroke-width="1.4" />'
            '<animateTransform attributeName="transform" type="rotate" from="0 16 16" to="360 16 16" dur="10s" repeatCount="indefinite" />'
            "</g>"
            f'<circle cx="16" cy="16" r="2.6" fill="{color}"><animate attributeName="opacity" values="0.4;1;0.4" dur="1.8s" repeatCount="indefinite" /></circle>'
        )
    if stage_id == "05":
        return (
            f'<path d="M 16 3.5 L 26.5 7.5 V 15.5 C 26.5 22 22 26.5 16 28.5 C 10 26.5 5.5 22 5.5 15.5 V 7.5 Z" fill="{color}" opacity="0.12"><animate attributeName="opacity" values="0.06;0.22;0.06" dur="2.6s" repeatCount="indefinite" /></path>'
            f'<path d="M 16 3.5 L 26.5 7.5 V 15.5 C 26.5 22 22 26.5 16 28.5 C 10 26.5 5.5 22 5.5 15.5 V 7.5 Z" fill="none" stroke="{color}" stroke-width="1.7" stroke-linejoin="round" />'
            f'<path d="M 10.8 16.2 L 14.3 19.7 L 21.5 12.2" fill="none" stroke="{color}" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round" />'
        )
    return (
        "<g>"
        f'<path d="M 24.5 12.5 A 9.5 9.5 0 0 0 8 10.5" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" />'
        f'<polygon points="25.8,8.8 25.2,13.6 20.8,12.2" fill="{color}" />'
        f'<path d="M 7.5 19.5 A 9.5 9.5 0 0 0 24 21.5" fill="none" stroke="{color}" stroke-width="1.8" stroke-linecap="round" />'
        f'<polygon points="6.2,23.2 6.8,18.4 11.2,19.8" fill="{color}" />'
        '<animateTransform attributeName="transform" type="rotate" from="0 16 16" to="360 16 16" dur="12s" repeatCount="indefinite" />'
        "</g>"
        f'<path d="M 16 11.2 L 17.3 14.7 L 20.8 16 L 17.3 17.3 L 16 20.8 L 14.7 17.3 L 11.2 16 L 14.7 14.7 Z" fill="{color}" />'
    )


def render_workflow(profile: dict[str, Any], theme: dict[str, Any]) -> str:
    """Render the 6-stage Engineering Workflow as an animated closed-loop delivery circuit."""
    w, h = 1200, 590
    t = theme
    is_light = t.get("name") == "light"
    steps = profile["workflow_steps"]

    palette = (
        ["#0891B2", "#0284C7", "#059669", "#7C3AED", "#2563EB", "#D97706"]
        if is_light
        else ["#22D3EE", "#38BDF8", "#34D399", "#A855F7", "#3B82F6", "#F59E0B"]
    )
    well_fill = "#E2E8F0" if is_light else "#0B1626"
    card_bot = "#F8FAFC" if is_light else "#0B1625"

    parts = [
        svg_open(
            w,
            h,
            "Engineering Workflow — Autonomous Delivery Circuit",
            "Six-stage closed-loop engineering methodology: Analyze, Design, Build, Automate, Validate, Improve with animated S-bus handoff and phase telemetry.",
        ),
        "  <defs>",
        '    <linearGradient id="wf-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="card-bg" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="{"0.98" if is_light else "0.94"}" />',
        f'      <stop offset="100%" stop-color="{card_bot}" stop-opacity="0.98" />',
        "    </linearGradient>",
        '    <radialGradient id="wf-glow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{"0.09" if is_light else "0.15"}" />',
        f'      <stop offset="65%" stop-color="{t["primary"]}" stop-opacity="0.04" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        '    <linearGradient id="sbus-grad" x1="100%" y1="0%" x2="0%" y2="0%">',
        f'      <stop offset="0%" stop-color="{palette[2]}" />',
        f'      <stop offset="50%" stop-color="{t["accent"]}" />',
        f'      <stop offset="100%" stop-color="{palette[3]}" />',
        "    </linearGradient>",
        '    <linearGradient id="sbus-comet" x1="100%" y1="0%" x2="0%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0" />',
        f'      <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="1" />',
        "    </linearGradient>",
        '    <pattern id="wf-grid" width="40" height="40" patternUnits="userSpaceOnUse">',
        f'      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="{"0.45" if is_light else "0.38"}" />',
        "    </pattern>",
        "  </defs>",
        "",
        "  <!-- Unified Outer Chassis -->",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#wf-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#wf-grid)" />',
        '  <ellipse cx="600" cy="305" rx="520" ry="230" fill="url(#wf-glow)">',
        '    <animate attributeName="opacity" values="0.65;1;0.65" dur="6s" repeatCount="indefinite" />',
        "  </ellipse>",
        "",
        "  <!-- 4-Corner HUD L-Brackets -->",
        f'  <path d="M 18 44 V 18 H 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} 18 H {w - 18} V 44" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M 18 {h - 44} V {h - 18} H 44" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        f'  <path d="M {w - 44} {h - 18} H {w - 18} V {h - 44}" fill="none" stroke="{t["secondary"]}" stroke-width="2" stroke-linecap="round" opacity="0.78" />',
        "",
        "  <!-- Header -->",
        f'  <text x="36" y="36" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="600" letter-spacing="1.4">SYSTEMS METHODOLOGY · CONTINUOUS DELIVERY LOOP</text>',
        f'  <text x="36" y="70" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="32" font-weight="700" letter-spacing="-0.4">Engineering Workflow</text>',
        f'  <text x="36" y="92" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14.5">From deep dependency analysis to automated validation and iterative refinement</text>',
        "",
        "  <!-- Header Live Telemetry Pill -->",
        f'  <rect x="868" y="26" width="300" height="38" rx="9" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <circle cx="890" cy="45" r="4.2" fill="{t["accent"]}">',
        '    <animate attributeName="opacity" values="0.35;1;0.35" dur="2.1s" repeatCount="indefinite" />',
        "  </circle>",
        f'  <text x="906" y="49.5" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="0.4">6 STAGES · CLOSED-LOOP CI/CD</text>',
        "",
        "  <!-- Central S-Bus Switchboard (Stage 03 to Stage 04) -->",
        f'  <path d="M 996 280 L 996 298 Q 996 308 986 308 L 214 308 Q 204 308 204 318 L 204 336" fill="none" stroke="{t["border"]}" stroke-width="2.4" />',
        '  <path d="M 996 280 L 996 298 Q 996 308 986 308 L 214 308 Q 204 308 204 318 L 204 336" fill="none" stroke="url(#sbus-grad)" stroke-width="2" stroke-dasharray="14 20">',
        '    <animate attributeName="stroke-dashoffset" from="0" to="-68" dur="2.4s" repeatCount="indefinite" />',
        "  </path>",
        "  <!-- S-Bus Comet Packet R->L -->",
        "  <g>",
        '    <rect x="0" y="-1.8" width="38" height="3.6" rx="1.8" fill="url(#sbus-comet)" />',
        f'    <circle cx="0" cy="0" r="3.4" fill="{t["accent"]}" />',
        '    <animateTransform attributeName="transform" type="translate" values="996 308;204 308" dur="3.6s" repeatCount="indefinite" />',
        "  </g>",
        f'  <circle cx="996" cy="308" r="5" fill="none" stroke="{palette[2]}" stroke-width="1.3"><animate attributeName="r" values="4;8.5;4" dur="2.4s" repeatCount="indefinite" /><animate attributeName="opacity" values="0.85;0.15;0.85" dur="2.4s" repeatCount="indefinite" /></circle>',
        f'  <circle cx="996" cy="308" r="2.6" fill="{palette[2]}" />',
        f'  <circle cx="204" cy="308" r="5" fill="none" stroke="{palette[3]}" stroke-width="1.3"><animate attributeName="r" values="4;8.5;4" dur="2.4s" begin="0.8s" repeatCount="indefinite" /><animate attributeName="opacity" values="0.85;0.15;0.85" dur="2.4s" begin="0.8s" repeatCount="indefinite" /></circle>',
        f'  <circle cx="204" cy="308" r="2.6" fill="{palette[3]}" />',
        "  <!-- Centered Switchboard Badge Pill -->",
        f'  <rect x="492" y="296" width="216" height="24" rx="12" fill="{t["surface"]}" stroke="{t["accent"]}" stroke-width="1.1" stroke-opacity="0.65" />',
        f'  <circle cx="510" cy="308" r="3" fill="{t["accent"]}"><animate attributeName="opacity" values="0.3;1;0.3" dur="1.8s" repeatCount="indefinite" /></circle>',
        f'  <text x="606" y="311.5" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="0.6">STAGE 03 → 04 · HANDOFF</text>',
        "",
        "  <!-- Closed-Loop Return Taps (Stage 06 to Dock, Dock to Stage 01 column) -->",
        f'  <line x1="996" y1="502" x2="996" y2="518" stroke="{palette[5]}" stroke-width="1.8" opacity="0.7" />',
        f'  <circle cx="996" cy="502" r="2.4" fill="{palette[5]}"><animate attributeName="cy" values="502;518" dur="1.6s" repeatCount="indefinite" /><animate attributeName="opacity" values="1;0.15" dur="1.6s" repeatCount="indefinite" /></circle>',
        f'  <line x1="204" y1="518" x2="204" y2="502" stroke="{palette[0]}" stroke-width="1.8" opacity="0.7" />',
        f'  <circle cx="204" cy="518" r="2.4" fill="{palette[0]}"><animate attributeName="cy" values="518;502" dur="1.6s" begin="0.8s" repeatCount="indefinite" /><animate attributeName="opacity" values="1;0.15" dur="1.6s" begin="0.8s" repeatCount="indefinite" /></circle>',
        f'  <text x="216" y="513" fill="{palette[0]}" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" letter-spacing="0.6">LOOP ↺</text>',
        "",
        "  <!-- Horizontal Inter-Stage Bridges -->",
    ]

    bridges = (
        (376, 197, palette[0], 0.0),
        (772, 197, palette[1], 0.5),
        (376, 419, palette[3], 1.0),
        (772, 419, palette[4], 1.5),
    )
    for gx, gy, c, d in bridges:
        parts.extend([
            f'  <line x1="{gx}" y1="{gy}" x2="{gx + 52}" y2="{gy}" stroke="{t["border"]}" stroke-width="2.2" />',
            f'  <line x1="{gx}" y1="{gy}" x2="{gx + 52}" y2="{gy}" stroke="{c}" stroke-width="1.8" stroke-dasharray="6 8" opacity="0.8">',
            '    <animate attributeName="stroke-dashoffset" values="14;0" dur="1.2s" repeatCount="indefinite" />',
            "  </line>",
            f'  <path d="M {gx + 15} {gy - 5} L {gx + 20} {gy} L {gx + 15} {gy + 5}" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><animate attributeName="opacity" values="0.2;1;0.2" dur="1.8s" begin="{d:.1f}s" repeatCount="indefinite" /></path>',
            f'  <path d="M {gx + 23} {gy - 5} L {gx + 28} {gy} L {gx + 23} {gy + 5}" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><animate attributeName="opacity" values="0.2;1;0.2" dur="1.8s" begin="{d + 0.2:.1f}s" repeatCount="indefinite" /></path>',
            f'  <path d="M {gx + 31} {gy - 5} L {gx + 36} {gy} L {gx + 31} {gy + 5}" fill="none" stroke="{c}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><animate attributeName="opacity" values="0.2;1;0.2" dur="1.8s" begin="{d + 0.4:.1f}s" repeatCount="indefinite" /></path>',
            f'  <circle cx="{gx}" cy="{gy}" r="2.8" fill="{c}"><animate attributeName="cx" values="{gx};{gx + 52}" dur="2.0s" begin="{d:.1f}s" repeatCount="indefinite" /><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.15;0.85;1" dur="2.0s" begin="{d:.1f}s" repeatCount="indefinite" /></circle>',
        ])

    card_w, card_h = 344, 166
    xs = (32, 428, 824)
    ys = (114, 336)

    for idx, step in enumerate(steps[:6]):
        col = idx % 3
        row = idx // 3
        cx = xs[col]
        cy = ys[row]
        accent = palette[idx % len(palette)]
        scan_dur = f"{5.0 + (idx % 3) * 0.6:.1f}"
        stage_id = str(step["id"])
        icon_svg = _stage_icon(stage_id, accent)
        chips = _STAGE_CHIPS.get(stage_id, ["Quality", "Precision"])

        if idx == 0:
            anim_stroke = (
                f'<animate attributeName="stroke" values="{t["border"]};{accent};{accent};{t["border"]};{t["border"]}" '
                'keyTimes="0;0.020;0.147;0.167;1" dur="9.6s" repeatCount="indefinite" />'
            )
        else:
            t0 = f"{idx / 6 - 0.02:.3f}"
            t1 = f"{idx / 6:.3f}"
            t2 = f"{min(0.960, (idx + 1) / 6 - 0.02):.3f}"
            t3 = f"{min(0.985, (idx + 1) / 6):.3f}"
            anim_stroke = (
                f'<animate attributeName="stroke" values="{t["border"]};{t["border"]};{accent};{accent};{t["border"]};{t["border"]}" '
                f'keyTimes="0;{t0};{t1};{t2};{t3};1" dur="9.6s" repeatCount="indefinite" />'
            )

        parts.extend([
            "",
            f'  <!-- Stage {esc(stage_id)}: {esc(step["label"])} -->',
            f'  <polygon points="{_chamfer_rect(cx, cy, card_w, card_h, 12)}" fill="url(#card-bg)" stroke="{t["border"]}" stroke-width="1.4">',
            f"    {anim_stroke}",
            "  </polygon>",
            f'  <line x1="{cx + 20}" y1="{cy}" x2="{cx + card_w - 20}" y2="{cy}" stroke="{accent}" stroke-width="1.4" opacity="0.35" />',
            f'  <rect x="{cx + 20}" y="{cy - 1.5:.1f}" width="56" height="3" rx="1.5" fill="{accent}">',
            f'    <animate attributeName="x" values="{cx + 20};{cx + 268};{cx + 20}" dur="{scan_dur}s" begin="{idx * 0.35:.2f}s" repeatCount="indefinite" />',
            "  </rect>",
            "  <!-- Icon Well -->",
            f'  <rect x="{cx + 18}" y="{cy + 18}" width="48" height="48" rx="10" fill="{well_fill}" stroke="{accent}" stroke-width="1.1" stroke-opacity="0.55" />',
            f'  <g transform="translate({cx + 26}, {cy + 26})">{icon_svg}</g>',
            "  <!-- Stage Heading -->",
            f'  <text x="{cx + 78}" y="{cy + 30}" fill="{accent}" font-family="{FONT_MONO}" font-size="10.5" font-weight="700" letter-spacing="1.2">STAGE {esc(stage_id)}</text>',
            f'  <circle cx="{cx + 322}" cy="{cy + 26}" r="4.5" fill="none" stroke="{accent}" stroke-width="1.1"><animate attributeName="r" values="3.5;7;3.5" dur="2.4s" begin="{idx * 0.4:.1f}s" repeatCount="indefinite" /><animate attributeName="opacity" values="0.85;0.15;0.85" dur="2.4s" begin="{idx * 0.4:.1f}s" repeatCount="indefinite" /></circle>',
            f'  <circle cx="{cx + 322}" cy="{cy + 26}" r="2.5" fill="{accent}" />',
            f'  <text x="{cx + 78}" y="{cy + 52}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="20" font-weight="700">{esc(step["label"])}</text>',
            f'  <text x="{cx + 78}" y="{cy + 69}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12">{esc(step["desc"])}</text>',
            f'  <line x1="{cx + 18}" y1="{cy + 82}" x2="{cx + 326}" y2="{cy + 82}" stroke="{t["border"]}" stroke-width="1" />',
        ])

        for c_idx, chip_label in enumerate(chips[:2]):
            tx = cx + 18 + c_idx * 160
            ty = cy + 93
            parts.extend([
                f'  <rect x="{tx}" y="{ty}" width="148" height="28" rx="6" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="0.95" />',
                f'  <circle cx="{tx + 11}" cy="{ty + 14}" r="2.5" fill="{accent}" />',
                f'  <text x="{tx + 21}" y="{ty + 18}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="11.5" font-weight="600">{esc(chip_label)}</text>',
            ])

        parts.append(
            f'  <text x="{cx + 18}" y="{cy + 148}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10">PHASE {esc(stage_id)}/06</text>'
        )
        for b in range(6):
            bx = cx + 198 + b * 22
            by = cy + 141
            is_filled = b <= idx
            is_active = b == idx
            if is_active:
                parts.append(
                    f'  <rect x="{bx}" y="{by}" width="18" height="7" rx="2.5" fill="{accent}"><animate attributeName="opacity" values="0.45;1;0.45" dur="1.6s" repeatCount="indefinite" /></rect>'
                )
            else:
                parts.append(
                    f'  <rect x="{bx}" y="{by}" width="18" height="7" rx="2.5" fill="{accent if is_filled else well_fill}" opacity="{"0.85" if is_filled else "1"}" />'
                )

    parts.extend([
        "",
        "  <!-- Bottom Chamfered Principles & Feedback Dock -->",
        f'  <polygon points="{_chamfer_rect(32, 518, 1136, 46, 9)}" fill="url(#card-bg)" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <line x1="996" y1="518" x2="204" y2="518" stroke="{t["accent"]}" stroke-width="1.6" stroke-dasharray="10 18" opacity="0.55">',
        '    <animate attributeName="stroke-dashoffset" from="0" to="-56" dur="2.8s" repeatCount="indefinite" />',
        "  </line>",
        f'  <rect x="32" y="528" width="4" height="26" fill="{t["accent"]}" />',
        f'  <text x="52" y="545" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="11.5" font-weight="600">CORE PRINCIPLES: UNDERSTAND FIRST · PROTECT EXISTING BEHAVIOR · AUTOMATE REPETITIVE WORK · VALIDATE BEFORE DEPLOY</text>',
        f'  <circle cx="968" cy="541" r="3.2" fill="{t["accent"]}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" /></circle>',
        f'  <text x="1148" y="545" text-anchor="end" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11" font-weight="700">CLOSED-LOOP · ZERO-JS SVG</text>',
        "</svg>",
    ])
    return "\n".join(parts) + "\n"
