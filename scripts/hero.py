"""Generator for assets/generated/hero-{theme}.svg."""

from __future__ import annotations

import math
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def _pixel_linux_grid() -> list[list[str]]:
    """36x36 crisp pixel-art sitting Tux (Linux) with high-contrast rim."""
    n = 36
    g = [["." for _ in range(n)] for _ in range(n)]

    def ellipse(cx: float, cy: float, rx: float, ry: float, ch: str) -> None:
        for y in range(n):
            for x in range(n):
                if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1.0:
                    g[y][x] = ch

    def tilted(cx: float, cy: float, rx: float, ry: float, deg: float, ch: str) -> None:
        rad = math.radians(deg)
        ca, sa = math.cos(rad), math.sin(rad)
        for y in range(n):
            for x in range(n):
                dx, dy = (x + 0.5) - cx, (y + 0.5) - cy
                u = dx * ca + dy * sa
                v = -dx * sa + dy * ca
                if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                    g[y][x] = ch

    # Outer electric-blue rim + dark slate body
    tilted(8.0, 21.0, 2.6, 7.2, 26.0, "o")
    tilted(28.0, 21.0, 2.6, 7.2, -26.0, "o")
    ellipse(18.0, 22.0, 9.2, 9.5, "o")
    ellipse(18.0, 9.5, 6.8, 6.5, "o")

    tilted(8.0, 21.0, 1.7, 6.0, 26.0, "b")
    tilted(28.0, 21.0, 1.7, 6.0, -26.0, "b")
    ellipse(18.0, 22.0, 8.0, 8.3, "b")
    ellipse(18.0, 9.5, 5.7, 5.4, "b")

    # White belly
    ellipse(18.0, 23.0, 5.8, 6.8, "*")
    ellipse(18.0, 17.0, 4.0, 3.2, "*")

    # Eyes (white ovals + cyan/dark pupils)
    ellipse(15.2, 8.2, 1.7, 2.3, "*")
    ellipse(20.8, 8.2, 1.7, 2.3, "*")
    g[8][15] = "#"
    g[8][20] = "#"

    # Golden beak
    for y in range(10, 14):
        hw = 3.6 * (1.0 - (y - 10) / 4.2)
        for x in range(int(18 - hw), int(18 + hw) + 1):
            g[y][x] = "y"

    # Webbed golden feet
    tilted(11.5, 31.8, 4.4, 2.1, -10.0, "y")
    tilted(24.5, 31.8, 4.4, 2.1, 10.0, "y")
    return g


def _pixel_dev_grid() -> list[list[str]]:
    """36x36 crisp pixel-art </> developer symbol (no outer frame)."""
    n = 36
    g = [["." for _ in range(n)] for _ in range(n)]

    # '<' bracket
    for i in range(9):
        for t in (0, 1, 2):
            g[18 - i][3 + i + t] = "#"
            g[18 + i][3 + i + t] = "#"
    # '/' slash
    for i in range(22):
        px = 21 - int(i * 0.42)
        for t in (0, 1, 2):
            g[7 + i][px + t] = "*"
    # '>' bracket
    for i in range(9):
        for t in (0, 1, 2):
            g[18 - i][32 - i - t] = "#"
            g[18 + i][32 - i - t] = "#"
    return g


def _pixel_python_grid() -> list[list[str]]:
    """36x36 crisp pixel-art Python dual-snake logo."""
    n = 36
    g = [["." for _ in range(n)] for _ in range(n)]

    # Top-left blue snake ('+')
    for y in range(4, 11):
        for x in range(12, 24):
            if y == 4 and x in (12, 23):
                continue
            g[y][x] = "+"
    for y in range(11, 18):
        for x in range(6, 24):
            if (y == 11 and x == 6) or (y == 17 and x == 6):
                continue
            if y >= 15 and x >= 18:
                continue
            g[y][x] = "+"
    for y in range(17, 23):
        for x in range(6, 12):
            g[y][x] = "+"
    g[6][14] = "*"
    g[6][15] = "*"
    g[7][14] = "*"
    g[7][15] = "*"

    # Bottom-right yellow snake ('y')
    for y in range(12, 18):
        for x in range(24, 30):
            g[y][x] = "y"
    for y in range(17, 24):
        for x in range(12, 30):
            if (y == 17 and x <= 17) or (y == 23 and x == 29):
                continue
            g[y][x] = "y"
    for y in range(24, 31):
        for x in range(12, 24):
            if y == 30 and x in (12, 23):
                continue
            g[y][x] = "y"
    g[27][20] = "*"
    g[27][21] = "*"
    g[28][20] = "*"
    g[28][21] = "*"
    return g


def _render_pixel_morph_scene(
    grid: list[list[str]],
    scene_idx: int,
    t: dict[str, Any],
    origin_x: float,
    origin_y: float,
) -> list[str]:
    """Render crisp 36x36 pixel-art scene clustered by (color, sector) for 60fps morphing."""
    palette = {
        "#": t["accent"],
        "+": t["secondary"],
        "o": t["secondary"],
        "b": t["primary"],
        "*": t["text_primary"],
        "y": t["accent"],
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

    cell = 5.0
    size = 4.2
    cx_grid, cy_grid = 17.5, 17.5
    num_sectors = 12

    clusters: dict[tuple[str, int], list[str]] = {}
    for r_idx, row in enumerate(grid):
        for c_idx, ch in enumerate(row):
            if ch not in palette:
                continue
            fill = palette[ch]
            ang = (math.atan2(r_idx - cy_grid, c_idx - cx_grid) + math.pi) / (2.0 * math.pi)
            sector = min(num_sectors - 1, int(ang * num_sectors))
            vx = origin_x + c_idx * cell
            vy = origin_y + r_idx * cell
            clusters.setdefault((fill, sector), []).append(
                f"M{vx:.1f},{vy:.1f}h{size}v{size}h-{size}z"
            )

    lines: list[str] = []
    for (fill, sector), cmds in clusters.items():
        mid_angle = ((sector + 0.5) / num_sectors) * 2.0 * math.pi - math.pi
        scatter = 34.0 + (sector % 3) * 14.0
        dx = math.cos(mid_angle) * scatter
        dy = math.sin(mid_angle) * scatter

        if tr_mode == "0_in_out":
            tr_vals = f"0 0; 0 0; {dx:.1f} {dy:.1f}; {dx:.1f} {dy:.1f}; 0 0"
            init_op = "1"
        elif tr_mode == "1_mid":
            tr_vals = f"{dx:.1f} {dy:.1f}; {dx:.1f} {dy:.1f}; 0 0; 0 0; {dx:.1f} {dy:.1f}; {dx:.1f} {dy:.1f}"
            init_op = "0"
        else:
            tr_vals = f"{dx:.1f} {dy:.1f}; {dx:.1f} {dy:.1f}; 0 0; 0 0; {dx:.1f} {dy:.1f}"
            init_op = "0"

        d_attr = "".join(cmds)
        lines.append(
            f'    <path d="{d_attr}" fill="{fill}" opacity="{init_op}">'
            f'<animateTransform attributeName="transform" type="translate" values="{tr_vals}" keyTimes="{kt}" dur="{dur}" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="{op_vals}" keyTimes="{kt}" dur="{dur}" repeatCount="indefinite" />'
            f"</path>"
        )
    return lines


def render_hero(
    profile: dict[str, Any],
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Developer Universe Hero SVG with crisp 36x36 pixel-art Linux/DEV/Python morph."""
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
            f"Developer Universe identity card for {profile['name']} with 36x36 pixel-art Linux, DEV </>, and Python morphing.",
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
        "  <!-- Right Holo-Stage: 36x36 Pixel Art Morph -->",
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
        f'    <text x="70" y="22" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">holo-stage · pixel.svg</text>',
        f'    <rect x="346" y="9" width="52" height="18" rx="4" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="372" y="21.5" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="10">60fps</text>',
        "",
        "    <!-- 36x36 Pixel Art Scenes: Linux -> DEV -> Python -->",
    ]

    parts.extend(_render_pixel_morph_scene(_pixel_linux_grid(), 0, t, 118.0, 46.0))
    parts.extend(_render_pixel_morph_scene(_pixel_dev_grid(), 1, t, 118.0, 46.0))
    parts.extend(_render_pixel_morph_scene(_pixel_python_grid(), 2, t, 118.0, 46.0))

    parts.extend([
        "",
        f'    <line x1="0" y1="236" x2="416" y2="236" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="208" y="256" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">linux  →  dev &lt;/&gt;  →  python</text>',
        "  </g>",
        "</svg>",
    ])
    return "\n".join(parts) + "\n"
