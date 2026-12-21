"""Generator for assets/generated/hero-{theme}.svg."""

from __future__ import annotations

import math
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def _render_linux_vector(t: dict[str, Any]) -> str:
    """Crisp vector Tux (Linux) silhouette with high-contrast rim so it pops on dark/light."""
    rim = t["secondary"]
    return (
        f'      <!-- Tux Silhouette + Rim -->\n'
        f'      <path d="M 80 10 C 56 10, 44 26, 46 48 C 36 62, 16 86, 12 104 C 10 112, 20 114, 30 104 C 34 100, 38 92, 42 86 C 40 112, 44 136, 56 146 C 68 154, 92 154, 104 146 C 116 136, 120 112, 118 86 C 122 92, 126 100, 130 104 C 140 114, 150 112, 148 104 C 144 86, 124 62, 114 48 C 116 26, 104 10, 80 10 Z" fill="#111827" stroke="{rim}" stroke-width="2.2" stroke-linejoin="round" />\n'
        f'      <!-- White Belly -->\n'
        f'      <path d="M 80 62 C 62 62, 50 82, 50 110 C 50 134, 62 146, 80 146 C 98 146, 110 134, 110 110 C 110 82, 98 62, 80 62 Z" fill="#F8FAFC" />\n'
        f'      <!-- Eyes -->\n'
        f'      <ellipse cx="67" cy="36" rx="8.5" ry="11.5" transform="rotate(-8 67 36)" fill="#F8FAFC" />\n'
        f'      <ellipse cx="93" cy="36" rx="8.5" ry="11.5" transform="rotate(8 93 36)" fill="#F8FAFC" />\n'
        f'      <ellipse cx="70" cy="38" rx="3.8" ry="5.2" fill="#0F172A" />\n'
        f'      <ellipse cx="90" cy="38" rx="3.8" ry="5.2" fill="#0F172A" />\n'
        f'      <circle cx="71.5" cy="35.5" r="1.4" fill="#FFFFFF" />\n'
        f'      <circle cx="91.5" cy="35.5" r="1.4" fill="#FFFFFF" />\n'
        f'      <!-- Beak -->\n'
        f'      <path d="M 63 48 C 72 42, 88 42, 97 48 C 99 52, 91 63, 80 65 C 69 63, 61 52, 63 48 Z" fill="#F59E0B" stroke="#D97706" stroke-width="1" />\n'
        f'      <path d="M 66 49 C 74 45, 86 45, 94 49 C 88 53, 72 53, 66 49 Z" fill="#FBBF24" />\n'
        f'      <!-- Webbed Feet -->\n'
        f'      <path d="M 60 142 C 48 140, 30 144, 24 152 C 22 156, 30 158, 38 156 C 42 160, 50 160, 56 156 C 62 158, 68 154, 66 148 Z" fill="#F59E0B" stroke="#D97706" stroke-width="1" />\n'
        f'      <path d="M 100 142 C 112 140, 130 144, 136 152 C 138 156, 130 158, 122 156 C 118 160, 110 160, 104 156 C 98 158, 92 154, 94 148 Z" fill="#F59E0B" stroke="#D97706" stroke-width="1" />'
    )


def _render_dev_vector(t: dict[str, Any]) -> str:
    """Crisp frameless </> developer symbol."""
    c1 = t["accent"]
    c2 = t["text_primary"]
    return (
        f'      <path d="M 54 44 L 14 82 L 54 120" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" />\n'
        f'      <line x1="94" y1="34" x2="66" y2="130" stroke="{c2}" stroke-width="12" stroke-linecap="round" />\n'
        f'      <path d="M 106 44 L 146 82 L 106 120" fill="none" stroke="{c1}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" />'
    )


def _render_python_vector(t: dict[str, Any]) -> str:
    """Crisp interlocking Python dual-snake logo."""
    blue = t["secondary"]
    gold = "#FACC15"
    return (
        f'      <!-- Blue Top-Left Snake -->\n'
        f'      <path d="M 79 16 C 55 16, 56 26, 56 26 L 56 38 L 80 38 L 80 43 L 46 43 C 34 43, 28 52, 28 66 C 28 80, 33 88, 44 88 L 54 88 L 54 75 C 54 64, 63 56, 75 56 L 98 56 C 107 56, 113 49, 113 40 L 113 26 C 113 18, 102 16, 79 16 Z" fill="{blue}" />\n'
        f'      <circle cx="67" cy="27" r="4.2" fill="#0F172A" />\n'
        f'      <circle cx="68" cy="26" r="1.4" fill="#FFFFFF" />\n'
        f'      <!-- Yellow Bottom-Right Snake -->\n'
        f'      <path d="M 81 148 C 105 148, 104 138, 104 138 L 104 126 L 80 126 L 80 121 L 114 121 C 126 121, 132 112, 132 98 C 132 84, 127 76, 116 76 L 106 76 L 106 89 C 106 100, 97 108, 85 108 L 62 108 C 53 108, 47 115, 47 124 L 47 138 C 47 146, 58 148, 81 148 Z" fill="{gold}" />\n'
        f'      <circle cx="93" cy="137" r="4.2" fill="#0F172A" />\n'
        f'      <circle cx="94" cy="136" r="1.4" fill="#FFFFFF" />'
    )


def _uniform_points_for_scene(scene_idx: int, count: int, t: dict[str, Any]) -> list[tuple[float, float, str]]:
    """Generate uniform, hole-free particle coordinates inside each logo's 160x164 local box."""
    pts: list[tuple[float, float, str]] = []
    # Uniform Fibonacci-spiral / polar-grid sampling inside each logo silhouette
    golden_angle = math.pi * (3.0 - math.sqrt(5.0))
    for i in range(count):
        frac = (i + 0.5) / count
        ang = i * golden_angle
        if scene_idx == 0:
            # Tux bounding pear
            r = math.sqrt(frac)
            x = 80.0 + math.cos(ang) * 52.0 * r
            y = 84.0 + math.sin(ang) * 66.0 * r
            if y < 56:
                col = "#F59E0B" if (abs(x - 80) < 16 and y > 44) else "#F8FAFC" if abs(x - 80) < 22 else t["secondary"]
            elif y > 138:
                col = "#F59E0B"
            else:
                col = "#F8FAFC" if abs(x - 80) < 26 else "#38BDF8"
        elif scene_idx == 1:
            # </> 3 strokes
            third = count // 3
            if i < third:
                u = (i / max(third, 1))
                x = 54.0 - 40.0 * (1.0 - abs(2 * u - 1))
                y = 44.0 + 76.0 * u
                col = t["accent"]
            elif i < 2 * third:
                u = ((i - third) / max(third, 1))
                x = 94.0 - 28.0 * u
                y = 34.0 + 96.0 * u
                col = t["text_primary"]
            else:
                u = ((i - 2 * third) / max(count - 2 * third, 1))
                x = 106.0 + 40.0 * (1.0 - abs(2 * u - 1))
                y = 44.0 + 76.0 * u
                col = t["accent"]
        else:
            # Python dual snakes
            r = math.sqrt(frac)
            x = 80.0 + math.cos(ang) * 48.0 * r
            y = 82.0 + math.sin(ang) * 58.0 * r
            col = t["secondary"] if (y < 82 or x < 64) else "#FACC15"

        pts.append((x, y, col))

    # Sort by angle around center (80, 82) for smooth non-crossing morph
    pts.sort(key=lambda p: (math.atan2(p[1] - 82.0, p[0] - 80.0), math.hypot(p[0] - 80.0, p[1] - 82.0)))
    return pts


def _render_hybrid_morph(t: dict[str, Any], ox: float, oy: float) -> list[str]:
    """Render 3 crisp vector resting logos + 300-particle uniform morph bridge."""
    dur = "12s"
    # Hold vector crisp during rest, fade out briefly during particle morph
    vec_op = [
        "1;1;0;0;0;0;1",
        "0;0;1;1;0;0;0",
        "0;0;0;0;1;1;0",
    ]
    vec_kt = "0;0.20;0.25;0.53;0.58;0.86;0.91;1"
    vec_op_fixed = [
        "1;1;0;0;0;0;0;1",
        "0;0;0;1;1;0;0;0",
        "0;0;0;0;0;1;1;0",
    ]
    # Simpler 8-keyframe timing:
    # 0.00-0.20: Linux crisp | 0.20-0.33: morph to DEV | 0.33-0.53: DEV crisp
    # 0.53-0.66: morph to Python | 0.66-0.86: Python crisp | 0.86-1.00: morph to Linux
    kt = "0;0.20;0.24;0.30;0.34;0.53;0.57;0.63;0.67;0.86;0.90;0.96;1"
    v_ops = [
        "1;1;0;0;0;0;0;0;0;0;0;1;1",
        "0;0;0;1;1;1;0;0;0;0;0;0;0",
        "0;0;0;0;0;0;0;1;1;1;0;0;0",
    ]
    p_op = "0;0;1;0;0;0;1;0;0;0;1;0;0"

    lines: list[str] = [f'    <g transform="translate({ox:.1f}, {oy:.1f})">']

    # Layer A: Crisp vector logos
    for idx, vec_svg in enumerate((_render_linux_vector(t), _render_dev_vector(t), _render_python_vector(t))):
        init_o = "1" if idx == 0 else "0"
        lines.extend([
            f'      <g opacity="{init_o}">',
            f'        <animate attributeName="opacity" values="{v_ops[idx]}" keyTimes="{kt}" dur="{dur}" repeatCount="indefinite" />',
            vec_svg,
            "      </g>",
        ])

    # Layer B: 300-particle uniform morph bridge (active only during transitions)
    count = 300
    s0 = _uniform_points_for_scene(0, count, t)
    s1 = _uniform_points_for_scene(1, count, t)
    s2 = _uniform_points_for_scene(2, count, t)
    seq = (0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2, 0, 0)
    scenes = (s0, s1, s2)

    lines.append(f'      <g opacity="0">')
    lines.append(f'        <animate attributeName="opacity" values="{p_op}" keyTimes="{kt}" dur="{dur}" repeatCount="indefinite" />')
    for i in range(count):
        frames = [scenes[j][i] for j in seq]
        xs = ";".join(f"{p[0]:.1f}" for p in frames)
        ys = ";".join(f"{p[1]:.1f}" for p in frames)
        cols = ";".join(p[2] for p in frames)
        lines.append(
            f'        <circle cx="{frames[0][0]:.1f}" cy="{frames[0][1]:.1f}" r="1.8" fill="{frames[0][2]}">'
            f'<animate attributeName="cx" values="{xs}" keyTimes="{kt}" dur="{dur}" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{ys}" keyTimes="{kt}" dur="{dur}" repeatCount="indefinite" />'
            f'<animate attributeName="fill" values="{cols}" keyTimes="{kt}" calcMode="discrete" dur="{dur}" repeatCount="indefinite" />'
            "</circle>"
        )
    lines.append("      </g>")
    lines.append("    </g>")
    return lines


def render_hero(
    profile: dict[str, Any],
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Developer Universe Hero SVG with crisp Linux/DEV/Python logos and particle morph."""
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

    parts = [
        svg_open(
            w,
            h,
            f"{profile['name']} — {profile['title']}",
            f"Developer Universe identity card for {profile['name']} with Linux, DEV </>, and Python morphing.",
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
        '    <linearGradient id="stage-bg" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="0.90" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0.98" />',
        "    </linearGradient>",
        '    <radialGradient id="hero-glow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.18" />',
        f'      <stop offset="65%" stop-color="{t["primary"]}" stop-opacity="0.05" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        '    <pattern id="hero-grid" width="36" height="36" patternUnits="userSpaceOnUse">',
        f'      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="0.45" />',
        "    </pattern>",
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
        "  <!-- Right Holo-Stage: Crisp Vector Resting + Particle Morph -->",
        '  <g transform="translate(734, 40)">',
        f'    <polygon points="12,0 404,0 416,12 416,258 404,270 12,270 0,258 0,12" fill="url(#stage-bg)" stroke="{t["border"]}" stroke-width="1.4" />',
        f'    <line x1="28" y1="0" x2="128" y2="0" stroke="{t["accent"]}" stroke-width="2.5" />',
        f'    <line x1="288" y1="0" x2="388" y2="0" stroke="{t["accent"]}" stroke-width="2.5" />',
        f'    <line x1="28" y1="270" x2="128" y2="270" stroke="{t["secondary"]}" stroke-width="2" />',
        f'    <line x1="288" y1="270" x2="388" y2="270" stroke="{t["secondary"]}" stroke-width="2" />',
        f'    <line x1="0" y1="36" x2="416" y2="36" stroke="{t["border"]}" stroke-width="1" />',
        f'    <circle cx="22" cy="18" r="4" fill="{t["primary"]}" />',
        f'    <circle cx="36" cy="18" r="4" fill="{t["secondary"]}" />',
        f'    <circle cx="50" cy="18" r="4" fill="{t["accent"]}" />',
        f'    <text x="70" y="22" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">holo-stage · morph.svg</text>',
        f'    <rect x="346" y="9" width="52" height="18" rx="4" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="372" y="21.5" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="10">60fps</text>',
        "",
        "    <!-- Hybrid Vector + Uniform Particle Morph: Linux -> DEV -> Python -->",
    ]

    parts.extend(_render_hybrid_morph(t, 128.0, 54.0))

    parts.extend([
        "",
        f'    <line x1="0" y1="236" x2="416" y2="236" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="208" y="256" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">linux  →  dev &lt;/&gt;  →  python</text>',
        "  </g>",
        "</svg>",
    ])
    return "\n".join(parts) + "\n"
