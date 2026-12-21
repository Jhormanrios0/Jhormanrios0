"""Generator for assets/generated/hero-{theme}.svg."""

from __future__ import annotations

import math
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def _build_code_grid() -> list[list[str]]:
    """44x28 high-density terminal + </> code art."""
    w, h = 44, 28
    g = [["." for _ in range(w)] for _ in range(h)]

    # Outer terminal frame
    for x in range(2, 42):
        g[2][x] = "o"
        g[3][x] = "o"
        g[6][x] = "o"
        g[25][x] = "o"
    for y in range(2, 26):
        g[y][2] = "o"
        g[y][3] = "o"
        g[y][40] = "o"
        g[y][41] = "o"
    # Window control dots
    for dx, col in ((5, "*"), (8, "#"), (11, "+")):
        g[4][dx] = col
        g[4][dx + 1] = col
        g[5][dx] = col
        g[5][dx + 1] = col

    # Crisp '<' bracket
    for i in range(5):
        for t in (0, 1):
            g[13 - i][10 + i + t] = "#"
            g[13 + i][10 + i + t] = "#"
    # Crisp '/' slash
    for i in range(10):
        g[18 - i][18 + (i // 2)] = "+"
        g[18 - i][19 + (i // 2)] = "+"
    # Crisp '>' bracket
    for i in range(5):
        for t in (0, 1):
            g[13 - i][32 - i - t] = "#"
            g[13 + i][32 - i - t] = "#"

    # Bottom status bars
    for x in range(7, 21):
        g[21][x] = "+"
    for x in range(24, 37):
        g[21][x] = "*"
    return g


def _build_cloud_api_grid() -> list[list[str]]:
    """44x28 high-density cloud + connected API nodes."""
    w, h = 44, 28
    g = [["." for _ in range(w)] for _ in range(h)]

    # Smooth composite cloud circles
    circles = [(22.0, 9.0, 5.5), (15.5, 11.0, 4.2), (28.5, 11.0, 4.2), (11.5, 12.5, 2.8), (32.5, 12.5, 2.8)]
    for y in range(2, 16):
        for x in range(6, 38):
            for cx, cy, r in circles:
                if math.hypot(x - cx, y - cy) <= r:
                    g[y][x] = "#" if y < 11 else "+"
                    break
    for x in range(10, 35):
        g[14][x] = "o"
        g[15][x] = "o"

    # API bus lines
    for y in range(16, 20):
        g[y][22] = "+"
    for x in range(10, 35):
        g[19][x] = "+"
    for nx in (10, 22, 34):
        g[20][nx] = "+"
        g[21][nx] = "+"
        for dy in range(22, 26):
            for dx in range(nx - 2, nx + 3):
                g[dy][dx] = "*" if nx == 22 else "#"
    return g


def _build_skyline_grid() -> list[list[str]]:
    """44x28 high-density 3D skyline + glowing star."""
    w, h = 44, 28
    g = [["." for _ in range(w)] for _ in range(h)]

    # Towers: (x0, x1, y_top, fill, window_col)
    towers = [
        (3, 6, 16, "o", "+"),
        (8, 12, 10, "#", "*"),
        (14, 18, 14, "+", "*"),
        (19, 24, 6, "#", "*"),
        (25, 29, 12, "o", "#"),
        (31, 35, 8, "#", "*"),
        (37, 40, 15, "o", "+"),
    ]
    for x0, x1, yt, fill, win in towers:
        for y in range(yt, 25):
            for x in range(x0, x1 + 1):
                if (y - yt) % 3 == 1 and x0 < x < x1 and (x - x0) % 2 == 1:
                    g[y][x] = win
                else:
                    g[y][x] = fill
    # Base ground line
    for x in range(2, 42):
        g[25][x] = "o"
    # Spire on tallest tower + floating star
    g[4][21] = "*"
    g[5][21] = "*"
    for sx, sy in ((10, 4), (10, 5), (9, 4), (11, 4), (33, 3), (33, 4), (32, 4), (34, 4)):
        g[sy][sx] = "*"
    return g


def _render_morph_scene(
    grid: list[list[str]],
    scene_idx: int,
    t: dict[str, Any],
    origin_x: float,
    origin_y: float,
) -> list[str]:
    """Render a 44x28 micro-particle scene with GPU-accelerated translate + opacity SMIL."""
    color_map = {
        "#": t["accent"],
        "+": t["secondary"],
        "o": t["primary"],
        "*": t["text_primary"],
    }
    dur = "12s"
    if scene_idx == 0:
        kt = "0;0.22;0.33;0.89;1"
        op_vals = "1;1;0;0;1"
        tr_mode = "0_in_out"
    elif scene_idx == 1:
        kt = "0;0.22;0.33;0.55;0.66;1"
        op_vals = "0;0;1;1;0;0"
        tr_mode = "1_mid"
    else:
        kt = "0;0.55;0.66;0.89;1"
        op_vals = "0;0;1;1;0"
        tr_mode = "2_end"

    lines: list[str] = []
    cell = 6.2
    sub_step = 3.1
    size = 2.3
    cx_grid, cy_grid = 21.5, 13.5

    for r_idx, row in enumerate(grid):
        for c_idx, ch in enumerate(row):
            if ch not in color_map:
                continue
            base_x = origin_x + c_idx * cell
            base_y = origin_y + r_idx * cell
            fill = color_map[ch]

            dx_raw = c_idx - cx_grid
            dy_raw = r_idx - cy_grid

            # Subdivide each cell into 2x2 micro-particles (88x56 effective bits)
            for s_idx, (ox, oy) in enumerate(((0.0, 0.0), (sub_step, 0.0), (0.0, sub_step), (sub_step, sub_step))):
                vx = base_x + ox
                vy = base_y + oy
                jitter = ((r_idx * 17 + c_idx * 31 + s_idx * 13) % 23) - 11
                angle = math.atan2(dy_raw, dx_raw) + math.radians(jitter * 3.0)
                scatter = 24.0 + ((r_idx * 11 + c_idx * 7 + s_idx * 19) % 42)
                dx = math.cos(angle) * scatter
                dy = math.sin(angle) * scatter

                if tr_mode == "0_in_out":
                    tr_vals = f"0 0; 0 0; {dx:.1f} {dy:.1f}; {dx:.1f} {dy:.1f}; 0 0"
                    init_op = "1"
                elif tr_mode == "1_mid":
                    tr_vals = f"{dx:.1f} {dy:.1f}; {dx:.1f} {dy:.1f}; 0 0; 0 0; {dx:.1f} {dy:.1f}; {dx:.1f} {dy:.1f}"
                    init_op = "0"
                else:
                    tr_vals = f"{dx:.1f} {dy:.1f}; {dx:.1f} {dy:.1f}; 0 0; 0 0; {dx:.1f} {dy:.1f}"
                    init_op = "0"

                lines.append(
                    f'    <rect x="{vx:.1f}" y="{vy:.1f}" width="{size}" height="{size}" rx="0.6" fill="{fill}" opacity="{init_op}">'
                    f'<animateTransform attributeName="transform" type="translate" values="{tr_vals}" keyTimes="{kt}" dur="{dur}" repeatCount="indefinite" />'
                    f'<animate attributeName="opacity" values="{op_vals}" keyTimes="{kt}" dur="{dur}" repeatCount="indefinite" />'
                    f"</rect>"
                )
    return lines


def render_hero(
    profile: dict[str, Any],
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Developer Universe Hero SVG with high-density 3-scene particle morphing."""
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
            f"Developer Universe identity card for {profile['name']} with high-density 3-scene particle morphing.",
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
        "  <!-- Right Holo-Stage: High-Density 44x28 Particle Morph -->",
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
        "    <!-- High-Density Morphing Particle Scenes -->",
    ]

    parts.extend(_render_morph_scene(_build_code_grid(), 0, t, 72.0, 48.0))
    parts.extend(_render_morph_scene(_build_cloud_api_grid(), 1, t, 72.0, 48.0))
    parts.extend(_render_morph_scene(_build_skyline_grid(), 2, t, 72.0, 48.0))

    parts.extend([
        "",
        f'    <line x1="0" y1="236" x2="416" y2="236" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="208" y="256" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">code &lt;/&gt;  →  cloud api  →  3d skyline</text>',
        "  </g>",
        "</svg>",
    ])
    return "\n".join(parts) + "\n"
