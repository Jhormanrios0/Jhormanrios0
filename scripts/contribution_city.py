"""Generator for assets/generated/contribution-city-{theme}.svg.

Implements a large, architectural 3D isometric visualization of GitHub's 53x7
contribution calendar featuring:
  1. Extruded 3D foundation plinth with locked rotating deck grid lines.
  2. Gradient-lit 3D skyscrapers using sqrt height scaling (spikes never flatten other days).
  3. Left-to-right staggered 3D wave rise-in and cosine-eased smooth camera sway (-6 deg to +6 deg).
  4. Peak-day landmark tower with glowing vertical antenna spire and dual pulsing halo.
  5. Full-width month timeline and chamfered 5-column HUD telemetry dock.
"""

from __future__ import annotations

import math
from datetime import datetime
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open

_CYCLE_DUR = "16s"
_BASE_ANGLES = (0.0, 0.0, 4.2, 6.0, 4.2, 0.0, -4.2, -6.0, -4.2, 0.0, 0.0)
_BASE_KEYTIMES = "0;0.14;0.22;0.30;0.38;0.48;0.58;0.66;0.74;0.84;1"
_SWAY_ANGLES = (4.2, 6.0, 4.2, 0.0, -4.2, -6.0, -4.2)
_SWAY_KEYTIMES = "0.22;0.30;0.38;0.48;0.58;0.66;0.74"


def _hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _mix_hex(hex_a: str, hex_b: str, t: float) -> str:
    ra, ga, ba = _hex_to_rgb(hex_a)
    rb, gb, bb = _hex_to_rgb(hex_b)
    r = round(ra * (1.0 - t) + rb * t)
    g = round(ga * (1.0 - t) + gb * t)
    b = round(ba * (1.0 - t) + bb * t)
    return f"#{r:02X}{g:02X}{b:02X}"


def _iso_rotate_project(
    u: float,
    v: float,
    angle_deg: float,
    cx_screen: float,
    cy_screen: float,
    tile_w: float,
    tile_h: float,
    height: float = 0.0,
) -> tuple[float, float]:
    """Rotate (u, v) around grid center by angle_deg, then project isometrically."""
    rad = math.radians(angle_deg)
    ca = math.cos(rad)
    sa = math.sin(rad)
    ur = u * ca - v * sa
    vr = u * sa + v * ca
    sx = cx_screen + (ur - vr) * (tile_w / 2.0)
    sy = cy_screen + (ur + vr) * (tile_h / 2.0) - height
    return sx, sy


def _level_index(count: int, max_count: int) -> int:
    if count <= 0 or max_count <= 0:
        return -1
    ratio = math.sqrt(count) / math.sqrt(max_count)
    if ratio >= 0.78:
        return 4
    if ratio >= 0.54:
        return 3
    if ratio >= 0.32:
        return 2
    if ratio >= 0.14:
        return 1
    return 0


def _fmt_pts(*pts: tuple[float, float]) -> str:
    return " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)


def _prism_faces_at_angle(
    u: float,
    v: float,
    half_size: float,
    height: float,
    angle_deg: float,
    cx_screen: float,
    cy_screen: float,
    tile_w: float,
    tile_h: float,
) -> tuple[str, str, str, tuple[float, float]]:
    """Compute (left_pts, right_pts, top_pts, top_center) for a rotated 3D prism."""
    bn = _iso_rotate_project(u - half_size, v - half_size, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    be = _iso_rotate_project(u + half_size, v - half_size, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    bs = _iso_rotate_project(u + half_size, v + half_size, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    bw = _iso_rotate_project(u - half_size, v + half_size, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)

    tn = (bn[0], bn[1] - height)
    te = (be[0], be[1] - height)
    ts = (bs[0], bs[1] - height)
    tw = (bw[0], bw[1] - height)

    left_pts = _fmt_pts(tw, ts, bs, bw)
    right_pts = _fmt_pts(ts, te, be, bs)
    top_pts = _fmt_pts(tn, te, ts, tw)
    top_center = _iso_rotate_project(u, v, angle_deg, cx_screen, cy_screen, tile_w, tile_h, height)
    return left_pts, right_pts, top_pts, top_center


def _slab_at_angle(
    angle_deg: float,
    cx_screen: float,
    cy_screen: float,
    tile_w: float,
    tile_h: float,
    slab_depth: float,
) -> tuple[str, str, str, str]:
    """Return (top_pts, left_wall_pts, right_wall_pts, front_rim_d) for the 3D plinth."""
    u0, u1 = -27.2, 27.2
    v0, v1 = -4.2, 4.2
    tn = _iso_rotate_project(u0, v0, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    te = _iso_rotate_project(u1, v0, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    ts = _iso_rotate_project(u1, v1, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    tw = _iso_rotate_project(u0, v1, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    bw = (tw[0], tw[1] + slab_depth)
    bs = (ts[0], ts[1] + slab_depth)
    be = (te[0], te[1] + slab_depth)
    top_pts = _fmt_pts(tn, te, ts, tw)
    left_wall = _fmt_pts(tw, ts, bs, bw)
    right_wall = _fmt_pts(ts, te, be, bs)
    front_rim = f"M{tw[0]:.1f},{tw[1]:.1f} L{ts[0]:.1f},{ts[1]:.1f} L{te[0]:.1f},{te[1]:.1f}"
    return top_pts, left_wall, right_wall, front_rim


def _draw_animated_iso_prism(
    u: float,
    v: float,
    w_idx: int,
    lvl: int,
    half_size: float,
    height: float,
    cx_screen: float,
    cy_screen: float,
    tile_w: float,
    tile_h: float,
    top_color: str,
    rim_stroke: str,
    accent_color: str,
    is_peak: bool = False,
) -> list[str]:
    """Emit gradient-lit 3D prism with staggered wave rise-in and cosine-eased sway."""
    r0 = 0.002 + (w_idx / 52.0) * 0.058
    r1 = r0 + 0.075
    s0 = 0.855 + (w_idx / 52.0) * 0.065
    s1 = min(0.998, s0 + 0.075)
    kt = f"0;{r0:.3f};{r1:.3f};{_SWAY_KEYTIMES};{s0:.3f};{s1:.3f};1"

    l_flat, r_flat, t_flat, c_flat = _prism_faces_at_angle(u, v, half_size, 0.0, 0.0, cx_screen, cy_screen, tile_w, tile_h)
    l_0, r_0, t_0, c_0 = _prism_faces_at_angle(u, v, half_size, height, 0.0, cx_screen, cy_screen, tile_w, tile_h)
    sway_faces = [
        _prism_faces_at_angle(u, v, half_size, height, ang, cx_screen, cy_screen, tile_w, tile_h)
        for ang in _SWAY_ANGLES
    ]

    l_vals = ";".join([l_flat, l_flat, l_0, *[f[0] for f in sway_faces], l_0, l_flat, l_flat])
    r_vals = ";".join([r_flat, r_flat, r_0, *[f[1] for f in sway_faces], r_0, r_flat, r_flat])
    t_vals = ";".join([t_flat, t_flat, t_0, *[f[2] for f in sway_faces], t_0, t_flat, t_flat])

    lines = [
        f'  <polygon points="{l_0}" fill="url(#bldg-l-{lvl})"><animate attributeName="points" values="{l_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" /></polygon>',
        f'  <polygon points="{r_0}" fill="url(#bldg-r-{lvl})"><animate attributeName="points" values="{r_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" /></polygon>',
        f'  <polygon points="{t_0}" fill="{top_color}" stroke="{rim_stroke}" stroke-width="0.6" stroke-opacity="0.55"><animate attributeName="points" values="{t_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" /></polygon>',
    ]

    if is_peak:
        spire_h = 18.0
        cx_seq = [c_flat[0], c_flat[0], c_0[0], *[f[3][0] for f in sway_faces], c_0[0], c_flat[0], c_flat[0]]
        cy_base_seq = [c_flat[1], c_flat[1], c_0[1], *[f[3][1] for f in sway_faces], c_0[1], c_flat[1], c_flat[1]]
        cy_tip_seq = [c_flat[1], c_flat[1], c_0[1] - spire_h, *[f[3][1] - spire_h for f in sway_faces], c_0[1] - spire_h, c_flat[1], c_flat[1]]
        cx_vals = ";".join(f"{x:.1f}" for x in cx_seq)
        cy_base_vals = ";".join(f"{y:.1f}" for y in cy_base_seq)
        cy_tip_vals = ";".join(f"{y:.1f}" for y in cy_tip_seq)
        op_vals = "0;0;1;1;1;1;1;1;1;1;1;0;0"
        lines.extend([
            f'  <line x1="{c_0[0]:.1f}" y1="{c_0[1]:.1f}" x2="{c_0[0]:.1f}" y2="{c_0[1] - spire_h:.1f}" stroke="{accent_color}" stroke-width="1.8" stroke-linecap="round">'
            f'<animate attributeName="x1" values="{cx_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="x2" values="{cx_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="y1" values="{cy_base_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="y2" values="{cy_tip_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="{op_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" /></line>',
            f'  <circle cx="{c_0[0]:.1f}" cy="{c_0[1] - spire_h:.1f}" r="4.8" fill="none" stroke="{accent_color}" stroke-width="1.2">'
            f'<animate attributeName="cx" values="{cx_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{cy_tip_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="r" values="3.5;7.5;3.5" dur="2.2s" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="0.85;0.15;0.85" dur="2.2s" repeatCount="indefinite" /></circle>',
            f'  <circle cx="{c_0[0]:.1f}" cy="{c_0[1] - spire_h:.1f}" r="2.4" fill="{accent_color}">'
            f'<animate attributeName="cx" values="{cx_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{cy_tip_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="{op_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" /></circle>',
        ])
    elif lvl >= 3:
        cx_seq = [c_flat[0], c_flat[0], c_0[0], *[f[3][0] for f in sway_faces], c_0[0], c_flat[0], c_flat[0]]
        cy_seq = [c_flat[1], c_flat[1], c_0[1], *[f[3][1] for f in sway_faces], c_0[1], c_flat[1], c_flat[1]]
        cx_vals = ";".join(f"{x:.1f}" for x in cx_seq)
        cy_vals = ";".join(f"{y:.1f}" for y in cy_seq)
        op_vals = "0;0;0.9;1;0.9;1;0.9;1;0.9;1;0.9;0;0"
        lines.append(
            f'  <circle cx="{c_0[0]:.1f}" cy="{c_0[1]:.1f}" r="2.2" fill="{accent_color}">'
            f'<animate attributeName="cx" values="{cx_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{cy_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="opacity" values="{op_vals}" keyTimes="{kt}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" /></circle>'
        )

    return lines


def _month_abbr(date_str: str) -> str:
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").strftime("%b")
    except ValueError:
        return ""


def render_contribution_city(
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render enlarged 1200x830 Contribution City SVG with 3D plinth, wave rise-in, and peak spire."""
    w, h = 1200, 830
    t = theme
    is_light = t.get("name") == "light"
    calendar = (github_data or {}).get("calendar")
    fetched_at = (github_data or {}).get("fetched_at", "Awaiting GitHub API sync")

    tile_w = 31.0
    tile_h = 11.4
    cx_screen = 600.0
    cy_screen = 394.0
    slab_depth = 12.0

    slab_frames = [
        _slab_at_angle(ang, cx_screen, cy_screen, tile_w, tile_h, slab_depth)
        for ang in _BASE_ANGLES
    ]
    slab_top_vals = "; ".join(s[0] for s in slab_frames)
    slab_left_vals = "; ".join(s[1] for s in slab_frames)
    slab_right_vals = "; ".join(s[2] for s in slab_frames)
    slab_rim_vals = "; ".join(s[3] for s in slab_frames)

    slab_left_color = "#CBD5E1" if is_light else "#0F223A"
    slab_right_color = "#94A3B8" if is_light else "#091526"
    slab_top_color = "#F1F5F9" if is_light else "#0D1B2E"

    parts = [
        svg_open(
            w,
            h,
            "The City I Built This Year — Contribution City",
            "Large 3D isometric visualization of GitHub contributions with extruded architectural plinth, wave rise-in, cosine-eased camera sway, and peak landmark spire.",
        ),
        "  <defs>",
        '    <linearGradient id="outer-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="hud-bg" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="{"0.96" if is_light else "0.88"}" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0.98" />',
        "    </linearGradient>",
        '    <linearGradient id="timeline-grad" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["border"]}" stop-opacity="0.1" />',
        f'      <stop offset="12%" stop-color="{t["accent"]}" stop-opacity="0.55" />',
        f'      <stop offset="88%" stop-color="{t["accent"]}" stop-opacity="0.55" />',
        f'      <stop offset="100%" stop-color="{t["border"]}" stop-opacity="0.1" />',
        "    </linearGradient>",
        '    <linearGradient id="bar-grad" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="{t["primary"]}" />',
        f'      <stop offset="100%" stop-color="{t["accent"]}" />',
        "    </linearGradient>",
        '    <radialGradient id="city-glow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="{"0.12" if is_light else "0.18"}" />',
        f'      <stop offset="62%" stop-color="{t["primary"]}" stop-opacity="{"0.04" if is_light else "0.06"}" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        '    <pattern id="bg-grid" width="40" height="40" patternUnits="userSpaceOnUse">',
        f'      <path d="M 40 0 L 0 0 0 40" fill="none" stroke="{t["grid"]}" stroke-width="0.8" stroke-opacity="{"0.5" if is_light else "0.35"}" />',
        "    </pattern>",
    ]

    for lvl, (_, left_c, right_c) in enumerate(t["city_levels"]):
        left_bot = _mix_hex(left_c, "#1E3A5F", 0.22) if is_light else _mix_hex(left_c, t["bg"], 0.52)
        right_bot = _mix_hex(right_c, "#0F172A", 0.28) if is_light else _mix_hex(right_c, t["bg"], 0.62)
        parts.extend([
            f'    <linearGradient id="bldg-l-{lvl}" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{left_c}" /><stop offset="100%" stop-color="{left_bot}" /></linearGradient>',
            f'    <linearGradient id="bldg-r-{lvl}" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="{right_c}" /><stop offset="100%" stop-color="{right_bot}" /></linearGradient>',
        ])

    parts.extend([
        "  </defs>",
        "",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#outer-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#bg-grid)" />',
        '  <ellipse cx="600" cy="390" rx="540" ry="230" fill="url(#city-glow)">',
        '    <animate attributeName="opacity" values="0.72;1;0.72" dur="6s" repeatCount="indefinite" />',
        "  </ellipse>",
        "",
        "  <!-- Unified HUD Corner Brackets -->",
        f'  <path d="M 18 44 V 18 H 44" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M {w - 44} 18 H {w - 18} V 44" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M 18 {h - 44} V {h - 18} H 44" fill="none" stroke="{t["secondary"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M {w - 44} {h - 18} H {w - 18} V {h - 44}" fill="none" stroke="{t["secondary"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        "",
        "  <!-- Header -->",
        f'  <text x="46" y="34" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.3">CONTRIBUTION SKYLINE · 53W × 7D ISOMETRIC</text>',
        f'  <text x="46" y="64" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="28" font-weight="700" letter-spacing="-0.4">The city I built this year</text>',
        f'  <text x="46" y="87" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">Every contribution builds a tower · height = √contributions · 3D architectural view</text>',
        "",
        "  <!-- Top-Right Legend Pill -->",
        f'  <rect x="908" y="24" width="246" height="32" rx="8" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <text x="954" y="44" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">Less</text>',
        f'  <rect x="964" y="34" width="14" height="12" rx="3" fill="{t["city_empty"]}" stroke="{t["border"]}" stroke-width="0.6" />',
    ])

    for idx, lvl_colors in enumerate(t["city_levels"]):
        parts.append(f'  <rect x="{984 + idx * 20}" y="34" width="14" height="12" rx="3" fill="{lvl_colors[0]}" />')

    parts.append(f'  <text x="1090" y="44" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">More</text>')
    if calendar and calendar.get("weeks"):
        period = f"{calendar.get('start_date', '')} → {calendar.get('end_date', '')}"
        parts.append(
            f'  <text x="1154" y="76" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">{esc(period)} · updated {esc(fetched_at)}</text>'
        )

    # Extruded 3D Architectural Foundation Plinth
    parts.extend([
        "",
        "  <!-- Extruded 3D Architectural Foundation Plinth -->",
        f'  <polygon points="{slab_frames[0][1]}" fill="{slab_left_color}" stroke="{t["border"]}" stroke-width="0.7">',
        f'    <animate attributeName="points" values="{slab_left_vals}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />',
        "  </polygon>",
        f'  <polygon points="{slab_frames[0][2]}" fill="{slab_right_color}" stroke="{t["border"]}" stroke-width="0.7">',
        f'    <animate attributeName="points" values="{slab_right_vals}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />',
        "  </polygon>",
        f'  <polygon points="{slab_frames[0][0]}" fill="{slab_top_color}" stroke="{t["border"]}" stroke-width="1">',
        f'    <animate attributeName="points" values="{slab_top_vals}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />',
        "  </polygon>",
        f'  <path d="{slab_frames[0][3]}" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-opacity="0.7">',
        f'    <animate attributeName="d" values="{slab_rim_vals}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />',
        "  </path>",
        "",
        "  <!-- Locked Rotating Deck Grid Lines -->",
        f'  <g opacity="{"0.45" if is_light else "0.32"}">',
    ])

    for g_u in range(-26, 27, 4):
        p1s = [_iso_rotate_project(g_u, -3.8, ang, cx_screen, cy_screen, tile_w, tile_h) for ang in _BASE_ANGLES]
        p2s = [_iso_rotate_project(g_u, 3.8, ang, cx_screen, cy_screen, tile_w, tile_h) for ang in _BASE_ANGLES]
        parts.append(
            f'    <line x1="{p1s[0][0]:.1f}" y1="{p1s[0][1]:.1f}" x2="{p2s[0][0]:.1f}" y2="{p2s[0][1]:.1f}" stroke="{t["border"]}" stroke-width="0.8">'
            f'<animate attributeName="x1" values="{";".join(f"{p[0]:.1f}" for p in p1s)}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="y1" values="{";".join(f"{p[1]:.1f}" for p in p1s)}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="x2" values="{";".join(f"{p[0]:.1f}" for p in p2s)}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="y2" values="{";".join(f"{p[1]:.1f}" for p in p2s)}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" /></line>'
        )

    for g_v in (-2.5, -1.5, -0.5, 0.5, 1.5, 2.5):
        p1s = [_iso_rotate_project(-26.8, g_v, ang, cx_screen, cy_screen, tile_w, tile_h) for ang in _BASE_ANGLES]
        p2s = [_iso_rotate_project(26.8, g_v, ang, cx_screen, cy_screen, tile_w, tile_h) for ang in _BASE_ANGLES]
        parts.append(
            f'    <line x1="{p1s[0][0]:.1f}" y1="{p1s[0][1]:.1f}" x2="{p2s[0][0]:.1f}" y2="{p2s[0][1]:.1f}" stroke="{t["border"]}" stroke-width="0.7">'
            f'<animate attributeName="x1" values="{";".join(f"{p[0]:.1f}" for p in p1s)}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="y1" values="{";".join(f"{p[1]:.1f}" for p in p1s)}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="x2" values="{";".join(f"{p[0]:.1f}" for p in p2s)}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="y2" values="{";".join(f"{p[1]:.1f}" for p in p2s)}" keyTimes="{_BASE_KEYTIMES}" dur="{_CYCLE_DUR}" begin="0s" repeatCount="indefinite" /></line>'
        )

    parts.append("  </g>")

    if not calendar or not calendar.get("weeks"):
        parts.extend([
            f'  <rect x="310" y="346" width="580" height="92" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5" />',
            f'  <text x="600" y="384" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="14" font-weight="700">AWAITING LIVE GITHUB CONTRIBUTION DATA</text>',
            f'  <text x="600" y="410" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">Run scripts/generate.py with GITHUB_TOKEN or trigger GitHub Actions to build the city.</text>',
        ])
    else:
        weeks = calendar["weeks"][-53:]
        all_counts = [
            int(d.get("contributionCount", 0))
            for wk in weeks
            for d in wk.get("contributionDays", [])
        ]
        max_count = max(all_counts) if all_counts else 1
        max_building_h = 142.0
        min_building_h = 10.0

        # Active cells sorted back-to-front by (week + day, week)
        active_cells: list[tuple[int, int, int]] = []
        for w_idx, wk in enumerate(weeks):
            for d_obj in wk.get("contributionDays", []):
                d_idx = int(d_obj.get("weekday", 0))
                cnt = int(d_obj.get("contributionCount", 0))
                if cnt > 0:
                    active_cells.append((w_idx, d_idx, cnt))
        active_cells.sort(key=lambda item: (item[0] + item[1], item[0]))

        # Identify single peak-day landmark tower (highest count, tie-break latest week/day)
        peak_cell: tuple[int, int, int] | None = None
        for item in active_cells:
            if peak_cell is None or item[2] > peak_cell[2] or (
                item[2] == peak_cell[2] and (item[0] > peak_cell[0] or (item[0] == peak_cell[0] and item[1] > peak_cell[1]))
            ):
                peak_cell = item

        for w_idx, d_idx, cnt in active_cells:
            u = w_idx - 26.0
            v = d_idx - 3.0
            lvl = _level_index(cnt, max_count)
            top_c, left_c, _ = t["city_levels"][lvl]
            rim_stroke = t["accent"] if lvl >= 3 else left_c
            bh = min_building_h + (math.sqrt(cnt) / math.sqrt(max(max_count, 1))) * max_building_h
            is_peak = peak_cell is not None and (w_idx, d_idx) == (peak_cell[0], peak_cell[1])
            parts.extend(
                _draw_animated_iso_prism(
                    u,
                    v,
                    w_idx,
                    lvl,
                    0.43,
                    bh,
                    cx_screen,
                    cy_screen,
                    tile_w,
                    tile_h,
                    top_c,
                    rim_stroke,
                    t["accent"],
                    is_peak=is_peak,
                )
            )

        # Full-Width Month Timeline (y = 616)
        seen_months: list[tuple[int, str]] = []
        last_month = ""
        for w_idx, wk in enumerate(weeks):
            days_in_wk = wk.get("contributionDays", [])
            if not days_in_wk:
                continue
            m = _month_abbr(str(days_in_wk[0].get("date", "")))
            if m and m != last_month:
                seen_months.append((w_idx, m))
                last_month = m

        parts.extend([
            "",
            "  <!-- Full-Width Month Timeline -->",
            '  <line x1="112" y1="616" x2="1088" y2="616" stroke="url(#timeline-grad)" stroke-width="1.2" />',
        ])
        for w_idx, m in seen_months:
            mx = 128.0 + (w_idx / max(len(weeks) - 1, 1)) * 944.0
            parts.extend([
                f'  <circle cx="{mx:.1f}" cy="616" r="2.2" fill="{t["accent"]}" />',
                f'  <text x="{mx:.1f}" y="633" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">{esc(m)}</text>',
            ])

        # Upgraded Chamfered HUD Telemetry Dock (x=40, y=648, w=1120, h=162)
        peak = calendar.get("peak_day", {})
        peak_count = peak.get("count", 0)
        peak_date = peak.get("date", "N/A")
        active_days = int(calendar["active_days"])
        year_pct = min(100, round((active_days / 365.0) * 100))

        dx, dy, dw, dh, ch = 40, 648, 1120, 162, 16
        dock_pts = (
            f"{dx + ch},{dy} {dx + dw - ch},{dy} {dx + dw},{dy + ch} "
            f"{dx + dw},{dy + dh - ch} {dx + dw - ch},{dy + dh} {dx + ch},{dy + dh} "
            f"{dx},{dy + dh - ch} {dx},{dy + ch}"
        )
        parts.extend([
            "",
            "  <!-- Chamfered HUD Telemetry Dock -->",
            f'  <polygon points="{dock_pts}" fill="url(#hud-bg)" stroke="{t["border"]}" stroke-width="1.6" />',
            f'  <path d="M {dx - 9} {dy + 28} V {dy + dh - 28}" stroke="{t["border"]}" stroke-width="1.6" />',
            f'  <path d="M {dx + dw + 9} {dy + 28} V {dy + dh - 28}" stroke="{t["border"]}" stroke-width="1.6" />',
            f'  <line x1="{dx + 36}" y1="{dy}" x2="{dx + 196}" y2="{dy}" stroke="{t["accent"]}" stroke-width="3" />',
            f'  <line x1="{dx + dw - 196}" y1="{dy}" x2="{dx + dw - 36}" y2="{dy}" stroke="{t["accent"]}" stroke-width="3" />',
            f'  <line x1="{dx + 36}" y1="{dy + dh}" x2="{dx + 196}" y2="{dy + dh}" stroke="{t["accent"]}" stroke-width="3" />',
            f'  <line x1="{dx + dw - 196}" y1="{dy + dh}" x2="{dx + dw - 36}" y2="{dy + dh}" stroke="{t["accent"]}" stroke-width="3" />',
        ])

        col_w = dw / 5.0
        for sep_idx in range(1, 5):
            sx = dx + sep_idx * col_w
            parts.append(
                f'  <line x1="{sx:.1f}" y1="{dy + 20}" x2="{sx:.1f}" y2="{dy + dh - 20}" stroke="{t["text_secondary"]}" stroke-width="1" stroke-opacity="0.22" />'
            )

        recent_weeks = weeks[-12:]
        wk_totals = [
            sum(int(d.get("contributionCount", 0)) for d in wk.get("contributionDays", []))
            for wk in recent_weeks
        ]
        max_wk = max(wk_totals) if wk_totals and max(wk_totals) > 0 else 1

        # Col 1: Contributions + Animated 12-week bar sparkline
        c1x = dx + 22
        parts.extend([
            f'  <rect x="{dx}" y="{dy + 28}" width="4" height="{dh - 56}" fill="{t["accent"]}" />',
            f'  <text x="{c1x}" y="{dy + 36}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="13" font-weight="600" letter-spacing="0.8">CONTRIBUTIONS</text>',
            f'  <text x="{c1x}" y="{dy + 98}" fill="{t["accent"]}" font-family="{FONT_SANS}" font-size="50" font-weight="700">{esc(format_number(calendar["total_contributions"]))}</text>',
            f'  <text x="{c1x}" y="{dy + 134}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">past 12 months</text>',
            f'  <path d="M{c1x + 172} {dy + 34} L{c1x + 177} {dy + 29} L{c1x + 181} {dy + 31} L{c1x + 187} {dy + 24}" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" />',
        ])
        for b_idx, w_val in enumerate(wk_totals):
            bh_full = max(6.0, (w_val / max_wk) * 44.0)
            bh_low = max(4.0, bh_full * 0.72)
            bx = c1x + 112 + b_idx * 6.8
            by_full = dy + 100 - bh_full
            by_low = dy + 100 - bh_low
            dur_spark = f"{2.6 + (b_idx % 4) * 0.35:.2f}"
            parts.append(
                f'  <rect x="{bx:.1f}" y="{by_full:.1f}" width="4.6" height="{bh_full:.1f}" rx="1.2" fill="{t["accent"]}" opacity="0.88">'
                f'<animate attributeName="height" values="{bh_full:.1f};{bh_low:.1f};{bh_full:.1f}" dur="{dur_spark}s" repeatCount="indefinite" />'
                f'<animate attributeName="y" values="{by_full:.1f};{by_low:.1f};{by_full:.1f}" dur="{dur_spark}s" repeatCount="indefinite" /></rect>'
            )

        # Col 2: Active Days + Gradient progress bar
        c2x = dx + col_w + 22
        bar_fill_w = max(6.0, (year_pct / 100.0) * 84.0)
        parts.extend([
            f'  <text x="{c2x:.1f}" y="{dy + 36}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="13" font-weight="600" letter-spacing="0.8">ACTIVE DAYS</text>',
            f'  <text x="{c2x:.1f}" y="{dy + 98}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="50" font-weight="700">{active_days}</text>',
            f'  <text x="{c2x:.1f}" y="{dy + 134}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">days active</text>',
            f'  <rect x="{c2x + 100:.1f}" y="{dy + 80}" width="84" height="9" rx="4.5" fill="{t["surface_elevated"]}" />',
            f'  <rect x="{c2x + 100:.1f}" y="{dy + 80}" width="{bar_fill_w:.1f}" height="9" rx="4.5" fill="url(#bar-grad)" />',
            f'  <circle cx="{c2x + 100 + bar_fill_w:.1f}" cy="{dy + 84.5:.1f}" r="4.5" fill="{t["accent"]}"><animate attributeName="opacity" values="0.5;1;0.5" dur="2.4s" repeatCount="indefinite" /></circle>',
            f'  <text x="{c2x + 184:.1f}" y="{dy + 134}" text-anchor="end" fill="{t["secondary"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="600">{year_pct}% year</text>',
            f'  <g transform="translate({c2x + 168:.1f}, {dy + 20}) scale(1.35)"><rect x="0" y="1" width="12" height="11" rx="2" fill="none" stroke="{t["secondary"]}" stroke-width="1.3" opacity="0.85" /><line x1="0" y1="5" x2="12" y2="5" stroke="{t["secondary"]}" stroke-width="1" opacity="0.85" /></g>',
        ])

        # Col 3: Longest Streak
        c3x = dx + col_w * 2 + 22
        parts.extend([
            f'  <text x="{c3x:.1f}" y="{dy + 36}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="13" font-weight="600" letter-spacing="0.8">LONGEST STREAK</text>',
            f'  <text x="{c3x:.1f}" y="{dy + 98}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="50" font-weight="700">{calendar["longest_streak"]}d</text>',
            f'  <text x="{c3x:.1f}" y="{dy + 134}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">consecutive days</text>',
            f'  <g transform="translate({c3x + 166:.1f}, {dy + 18}) scale(1.35)"><polygon points="8,1 10,5.5 14,6 11,9 12,13 8,11 4,13 5,9 2,6 6,5.5" fill="none" stroke="{t["secondary"]}" stroke-width="1.3" opacity="0.85" /></g>',
        ])

        # Col 4: Current Streak + Concentric radar pulse
        c4x = dx + col_w * 3 + 22
        parts.extend([
            f'  <text x="{c4x:.1f}" y="{dy + 36}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="13" font-weight="600" letter-spacing="0.8">CURRENT STREAK</text>',
            f'  <text x="{c4x:.1f}" y="{dy + 98}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="50" font-weight="700">{calendar["current_streak"]}d</text>',
            f'  <text x="{c4x:.1f}" y="{dy + 134}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">active momentum</text>',
            f'  <circle cx="{c4x + 176:.1f}" cy="{dy + 30}" r="8" fill="none" stroke="{t["accent"]}" stroke-width="1.5"><animate attributeName="r" values="6;12;6" dur="2.2s" repeatCount="indefinite" /><animate attributeName="opacity" values="0.85;0.1;0.85" dur="2.2s" repeatCount="indefinite" /></circle>',
            f'  <circle cx="{c4x + 176:.1f}" cy="{dy + 30}" r="3.5" fill="{t["accent"]}" />',
        ])

        # Col 5: Peak Day
        c5x = dx + col_w * 4 + 22
        parts.extend([
            f'  <text x="{c5x:.1f}" y="{dy + 36}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="13" font-weight="600" letter-spacing="0.8">PEAK DAY</text>',
            f'  <text x="{c5x:.1f}" y="{dy + 98}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="50" font-weight="700">{peak_count}</text>',
            f'  <text x="{c5x:.1f}" y="{dy + 134}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="12.5">contribs · {esc(peak_date)}</text>',
            f'  <path d="M{c5x + 168:.1f} {dy + 34} L{c5x + 173:.1f} {dy + 29} L{c5x + 177:.1f} {dy + 31} L{c5x + 183:.1f} {dy + 24}" fill="none" stroke="{t["accent"]}" stroke-width="2" stroke-linecap="round" />',
        ])

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
