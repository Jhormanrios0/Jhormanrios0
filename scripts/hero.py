"""Generator for assets/generated/hero-{theme}.svg."""

from __future__ import annotations

import math
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def _floyd_steinberg_serpentine(buf: list[list[float]]) -> list[tuple[int, int]]:
    """Convert a 2D [0..1] intensity buffer into 1-bit stipple points using serpentine Floyd-Steinberg."""
    h = len(buf)
    w = len(buf[0])
    work = [row[:] for row in buf]
    pts: list[tuple[int, int]] = []

    for y in range(h):
        xs = range(w) if y % 2 == 0 else range(w - 1, -1, -1)
        step = 1 if y % 2 == 0 else -1
        for x in xs:
            old = work[y][x]
            new = 1.0 if old >= 0.5 else 0.0
            if new > 0.5:
                pts.append((x, y))
            err = old - new
            if 0 <= x + step < w:
                work[y][x + step] += err * (7.0 / 16.0)
            if y + 1 < h:
                if 0 <= x - step < w:
                    work[y + 1][x - step] += err * (3.0 / 16.0)
                work[y + 1][x] += err * (5.0 / 16.0)
                if 0 <= x + step < w:
                    work[y + 1][x + step] += err * (1.0 / 16.0)
    return pts


def _edge_ring(mask: list[list[bool]], thickness: float = 1.8) -> list[list[float]]:
    """Return high-intensity contour lines around a boolean mask."""
    h, w = len(mask), len(mask[0])
    out = [[0.0 for _ in range(w)] for _ in range(h)]
    r = int(math.ceil(thickness))
    for y in range(h):
        for x in range(w):
            if not mask[y][x]:
                continue
            is_edge = False
            for dy in range(-r, r + 1):
                for dx in range(-r, r + 1):
                    ny, nx = y + dy, x + dx
                    if ny < 0 or ny >= h or nx < 0 or nx >= w or not mask[ny][nx]:
                        if dx * dx + dy * dy <= thickness * thickness:
                            is_edge = True
                            break
                if is_edge:
                    break
            if is_edge:
                out[y][x] = 0.95
    return out


def _stipple_linux() -> list[tuple[int, int]]:
    """120x120 1-bit stippled Tux penguin (contours + shaded flippers/head, open belly)."""
    n = 120
    body = [[False for _ in range(n)] for _ in range(n)]
    belly = [[False for _ in range(n)] for _ in range(n)]
    eye_w = [[False for _ in range(n)] for _ in range(n)]
    beak = [[False for _ in range(n)] for _ in range(n)]
    feet = [[False for _ in range(n)] for _ in range(n)]

    def mark_ellipse(m: list[list[bool]], cx: float, cy: float, rx: float, ry: float, deg: float = 0.0) -> None:
        rad = math.radians(deg)
        ca, sa = math.cos(rad), math.sin(rad)
        for y in range(n):
            for x in range(n):
                dx, dy = x - cx, y - cy
                u = dx * ca + dy * sa
                v = -dx * sa + dy * ca
                if (u / rx) ** 2 + (v / ry) ** 2 <= 1.0:
                    m[y][x] = True

    # Sitting Tux anatomy
    mark_ellipse(body, 30.0, 68.0, 7.5, 22.0, 26.0)
    mark_ellipse(body, 90.0, 68.0, 7.5, 22.0, -26.0)
    mark_ellipse(body, 60.0, 72.0, 26.0, 26.0)
    mark_ellipse(body, 60.0, 32.0, 18.0, 17.0)

    mark_ellipse(belly, 60.0, 74.0, 18.5, 21.0)
    mark_ellipse(belly, 60.0, 56.0, 13.0, 10.0)

    mark_ellipse(eye_w, 52.0, 29.0, 4.5, 6.0, -8.0)
    mark_ellipse(eye_w, 68.0, 29.0, 4.5, 6.0, 8.0)

    for y in range(34, 46):
        hw = 11.0 * (1.0 - (y - 34) / 13.0)
        for x in range(int(60 - hw), int(60 + hw) + 1):
            beak[y][x] = True

    mark_ellipse(feet, 39.0, 101.0, 14.0, 6.5, -10.0)
    mark_ellipse(feet, 81.0, 101.0, 14.0, 6.5, 10.0)

    # Combine contours + shaded dark regions into grayscale buffer
    buf = [[0.0 for _ in range(n)] for _ in range(n)]
    e_body = _edge_ring(body, 2.0)
    e_belly = _edge_ring(belly, 1.8)
    e_eye = _edge_ring(eye_w, 1.5)
    e_beak = _edge_ring(beak, 1.6)
    e_feet = _edge_ring(feet, 1.8)

    for y in range(n):
        for x in range(n):
            val = 0.0
            if body[y][x] and not belly[y][x]:
                # Stipple shading on head and flippers
                val = 0.34 + 0.14 * math.sin(x * 0.25) * math.cos(y * 0.25)
            if beak[y][x] or feet[y][x]:
                val = max(val, 0.22)
            val = max(val, e_body[y][x], e_belly[y][x], e_eye[y][x], e_beak[y][x], e_feet[y][x])
            # Pupils
            if (x - 53) ** 2 + (y - 30) ** 2 <= 4.5 or (x - 67) ** 2 + (y - 30) ** 2 <= 4.5:
                val = 0.95
            buf[y][x] = min(1.0, val)

    return _floyd_steinberg_serpentine(buf)


def _stipple_dev() -> list[tuple[int, int]]:
    """120x120 1-bit stippled </> developer emblem."""
    n = 120
    mask = [[False for _ in range(n)] for _ in range(n)]

    def draw_thick_seg(x0: float, y0: float, x1: float, y1: float, radius: float) -> None:
        steps = 80
        for s in range(steps + 1):
            t = s / steps
            cx = x0 + (x1 - x0) * t
            cy = y0 + (y1 - y0) * t
            for y in range(max(0, int(cy - radius - 1)), min(n, int(cy + radius + 2))):
                for x in range(max(0, int(cx - radius - 1)), min(n, int(cx + radius + 2))):
                    if (x - cx) ** 2 + (y - cy) ** 2 <= radius * radius:
                        mask[y][x] = True

    draw_thick_seg(42, 32, 16, 60, 4.5)
    draw_thick_seg(16, 60, 42, 88, 4.5)
    draw_thick_seg(70, 24, 50, 96, 4.2)
    draw_thick_seg(78, 32, 104, 60, 4.5)
    draw_thick_seg(104, 60, 78, 88, 4.5)

    edges = _edge_ring(mask, 1.8)
    buf = [[0.0 for _ in range(n)] for _ in range(n)]
    for y in range(n):
        for x in range(n):
            if mask[y][x]:
                buf[y][x] = max(0.42, edges[y][x])
    return _floyd_steinberg_serpentine(buf)


def _stipple_python() -> list[tuple[int, int]]:
    """120x120 1-bit stippled Python dual-snake logo."""
    n = 120
    s1 = [[False for _ in range(n)] for _ in range(n)]
    s2 = [[False for _ in range(n)] for _ in range(n)]

    for y in range(16, 36):
        for x in range(38, 82):
            if y < 20 and (x < 44 or x > 76):
                continue
            s1[y][x] = True
    for y in range(36, 58):
        for x in range(20, 82):
            if y >= 50 and x >= 60:
                continue
            s1[y][x] = True
    for y in range(58, 76):
        for x in range(20, 38):
            s1[y][x] = True

    for y in range(44, 62):
        for x in range(82, 100):
            s2[y][x] = True
    for y in range(62, 84):
        for x in range(38, 100):
            if y <= 70 and x <= 58:
                continue
            s2[y][x] = True
    for y in range(84, 104):
        for x in range(38, 82):
            if y > 100 and (x < 44 or x > 76):
                continue
            s2[y][x] = True

    # Cut eyes
    for m, ex, ey in ((s1, 48, 26), (s2, 72, 94)):
        for y in range(ey - 4, ey + 5):
            for x in range(ex - 4, ex + 5):
                if (x - ex) ** 2 + (y - ey) ** 2 <= 12:
                    m[y][x] = False

    e1 = _edge_ring(s1, 1.8)
    e2 = _edge_ring(s2, 1.8)
    buf = [[0.0 for _ in range(n)] for _ in range(n)]
    for y in range(n):
        for x in range(n):
            if s1[y][x]:
                buf[y][x] = max(0.32, e1[y][x])
            if s2[y][x]:
                buf[y][x] = max(buf[y][x], 0.44, e2[y][x])
    return _floyd_steinberg_serpentine(buf)


def _render_stipple_morph_scene(
    pts: list[tuple[int, int]],
    scene_idx: int,
    t: dict[str, Any],
    origin_x: float,
    origin_y: float,
) -> list[str]:
    """Cluster 1-bit stipple dots into 24 angular-sector <path> nodes for 60fps morphing."""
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

    scale = 1.5
    dot = 1.25
    cx, cy = 60.0, 60.0
    num_sectors = 24
    clusters: dict[int, list[str]] = {}

    for px, py in pts:
        ang = (math.atan2(py - cy, px - cx) + math.pi) / (2.0 * math.pi)
        sector = min(num_sectors - 1, int(ang * num_sectors))
        vx = origin_x + px * scale
        vy = origin_y + py * scale
        clusters.setdefault(sector, []).append(f"M{vx:.1f},{vy:.1f}h{dot}v{dot}h-{dot}z")

    lines: list[str] = []
    for sector, cmds in clusters.items():
        mid_angle = ((sector + 0.5) / num_sectors) * 2.0 * math.pi - math.pi
        scatter = 32.0 + (sector % 4) * 12.0
        dx = math.cos(mid_angle) * scatter
        dy = math.sin(mid_angle) * scatter
        fill = t["accent"] if sector % 2 == 0 else t["secondary"]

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
    """Render Developer Universe Hero SVG with 1-bit stipple Linux/DEV/Python morph."""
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
            f"Developer Universe identity card for {profile['name']} with 1-bit stippled Linux, DEV </>, and Python morphing.",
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
        "  <!-- Right Holo-Stage: 1-BIT Floyd-Steinberg Stipple Morph -->",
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
        f'    <text x="70" y="22" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">VISUAL.MAP</text>',
        f'    <rect x="314" y="9" width="84" height="18" rx="4" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="356" y="21.5" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="9.5">120x120 / 1-BIT</text>',
        "",
        "    <!-- 1-Bit Stippled Scenes: Linux -> DEV -> Python -->",
    ]

    parts.extend(_render_stipple_morph_scene(_stipple_linux(), 0, t, 118.0, 46.0))
    parts.extend(_render_stipple_morph_scene(_stipple_dev(), 1, t, 118.0, 46.0))
    parts.extend(_render_stipple_morph_scene(_stipple_python(), 2, t, 118.0, 46.0))

    parts.extend([
        "",
        f'    <line x1="0" y1="236" x2="416" y2="236" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="208" y="256" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">FS/SERPENTINE · linux → dev &lt;/&gt; → python</text>',
        "  </g>",
        "</svg>",
    ])
    return "\n".join(parts) + "\n"
