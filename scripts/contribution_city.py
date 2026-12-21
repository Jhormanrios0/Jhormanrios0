"""Generator for assets/generated/contribution-city-{theme}.svg.

Implements a true isometric 3D projection of GitHub's 53x7 contribution calendar
with:
  1. Staggered 3D rise-in extrusion animation on load (h: 0 -> bh).
  2. Smooth continuous 3D camera yaw sway (-14 deg to +14 deg) using real 2D
     ground-plane rotation before isometric projection, preserving exact
     painter's-algorithm depth order.
  3. Square-root height scaling so spike days never flatten the rest of the city.
"""

from __future__ import annotations

import math
from datetime import datetime
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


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
    ur = u * math.cos(rad) - v * math.sin(rad)
    vr = u * math.sin(rad) + v * math.cos(rad)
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
    # Base corners: North(u-h, v-h), East(u+h, v-h), South(u+h, v+h), West(u-h, v+h)
    bn = _iso_rotate_project(u - half_size, v - half_size, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    be = _iso_rotate_project(u + half_size, v - half_size, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    bs = _iso_rotate_project(u + half_size, v + half_size, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)
    bw = _iso_rotate_project(u - half_size, v + half_size, angle_deg, cx_screen, cy_screen, tile_w, tile_h, 0.0)

    tn = (bn[0], bn[1] - height)
    te = (be[0], be[1] - height)
    ts = (bs[0], bs[1] - height)
    tw = (bw[0], bw[1] - height)

    def fmt(*pts: tuple[float, float]) -> str:
        return " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)

    # Front-left face (West -> South) and Front-right face (South -> East)
    left_pts = fmt(tw, ts, bs, bw)
    right_pts = fmt(ts, te, be, bs)
    top_pts = fmt(tn, te, ts, tw)
    top_center = _iso_rotate_project(u, v, angle_deg, cx_screen, cy_screen, tile_w, tile_h, height)
    return left_pts, right_pts, top_pts, top_center


def _draw_animated_iso_prism(
    u: float,
    v: float,
    half_size: float,
    height: float,
    cx_screen: float,
    cy_screen: float,
    tile_w: float,
    tile_h: float,
    top_color: str,
    left_color: str,
    right_color: str,
    stroke_color: str,
    rise_delay: float,
    animate_beacon: bool = False,
    beacon_color: str = "#22D3EE",
) -> list[str]:
    """Emit 3D prism polygons with 3D rise-in extrusion + continuous 3D camera sway."""
    l_flat, r_flat, t_flat, _ = _prism_faces_at_angle(u, v, half_size, 0.0, 0.0, cx_screen, cy_screen, tile_w, tile_h)
    l_0, r_0, t_0, c_0 = _prism_faces_at_angle(u, v, half_size, height, 0.0, cx_screen, cy_screen, tile_w, tile_h)
    l_p, r_p, t_p, c_p = _prism_faces_at_angle(u, v, half_size, height, 10.0, cx_screen, cy_screen, tile_w, tile_h)
    l_n, r_n, t_n, c_n = _prism_faces_at_angle(u, v, half_size, height, -10.0, cx_screen, cy_screen, tile_w, tile_h)

    cycle_dur = "13s"
    key_times = "0;0.10;0.30;0.50;0.70;0.88;1"

    def poly(flat_pts: str, p0: str, pp: str, pn: str, fill: str, stroke: str = "none", sw: str = "0") -> str:
        # Seamless loop: flat -> rise -> sway +10 -> center -> sway -10 -> center -> shrink to flat
        vals = f"{flat_pts}; {p0}; {pp}; {p0}; {pn}; {p0}; {flat_pts}"
        s_attr = f' stroke="{stroke}" stroke-width="{sw}" stroke-opacity="0.65"' if stroke != "none" else ""
        return (
            f'  <polygon points="{p0}" fill="{fill}"{s_attr}>'
            f'<animate attributeName="points" values="{vals}" keyTimes="{key_times}" dur="{cycle_dur}" begin="0s" repeatCount="indefinite" />'
            f"</polygon>"
        )

    lines = [
        poly(l_flat, l_0, l_p, l_n, left_color),
        poly(r_flat, r_0, r_p, r_n, right_color),
        poly(t_flat, t_0, t_p, t_n, top_color, stroke=beacon_color if animate_beacon else "none", sw="0.7" if animate_beacon else "0"),
    ]

    if animate_beacon:
        cx_vals = f"{c_0[0]:.1f};{c_0[0]:.1f};{c_p[0]:.1f};{c_0[0]:.1f};{c_n[0]:.1f};{c_0[0]:.1f};{c_0[0]:.1f}"
        cy_vals = f"{c_0[1]:.1f};{c_0[1]:.1f};{c_p[1]:.1f};{c_0[1]:.1f};{c_n[1]:.1f};{c_0[1]:.1f};{c_0[1]:.1f}"
        lines.append(
            f'  <circle cx="{c_0[0]:.1f}" cy="{c_0[1]:.1f}" r="2.2" fill="{beacon_color}">'
            f'<animate attributeName="opacity" values="0;0.9;1;0.9;1;0.9;0" keyTimes="{key_times}" dur="{cycle_dur}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="cx" values="{cx_vals}" keyTimes="{key_times}" dur="{cycle_dur}" begin="0s" repeatCount="indefinite" />'
            f'<animate attributeName="cy" values="{cy_vals}" keyTimes="{key_times}" dur="{cycle_dur}" begin="0s" repeatCount="indefinite" />'
            f"</circle>"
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
    """Render Contribution City SVG with 3D rise-in extrusion and 3D camera sway."""
    w, h = 1200, 626
    t = theme
    calendar = (github_data or {}).get("calendar")
    fetched_at = (github_data or {}).get("fetched_at", "Awaiting GitHub API sync")

    # Centered isometric geometry for 53 weeks (u in [-26, 26]) x 7 days (v in [-3, 3])
    tile_w = 21.0
    tile_h = 10.5
    cx_screen = 600.0
    cy_screen = 312.0

    def slab_pts_at(angle: float) -> str:
        p1 = _iso_rotate_project(-27.2, -4.2, angle, cx_screen, cy_screen, tile_w, tile_h)
        p2 = _iso_rotate_project(27.2, -4.2, angle, cx_screen, cy_screen, tile_w, tile_h)
        p3 = _iso_rotate_project(27.2, 4.2, angle, cx_screen, cy_screen, tile_w, tile_h)
        p4 = _iso_rotate_project(-27.2, 4.2, angle, cx_screen, cy_screen, tile_w, tile_h)
        return f"{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f} {p4[0]:.1f},{p4[1]:.1f}"

    slab_0 = slab_pts_at(0.0)
    slab_p = slab_pts_at(10.0)
    slab_n = slab_pts_at(-10.0)
    slab_vals = f"{slab_0}; {slab_0}; {slab_p}; {slab_0}; {slab_n}; {slab_0}; {slab_0}"

    parts = [
        svg_open(
            w,
            h,
            "The City I Built This Year — Contribution City",
            "Animated 3D isometric visualization of GitHub contributions with rise-in extrusion and gentle 3D camera sway.",
        ),
        "  <defs>",
        '    <linearGradient id="outer-bg" x1="0%" y1="0%" x2="100%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["bg"]}" />',
        f'      <stop offset="100%" stop-color="{t["surface"]}" />',
        "    </linearGradient>",
        '    <linearGradient id="hud-bg" x1="0%" y1="0%" x2="0%" y2="100%">',
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="0.82" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0.98" />',
        "    </linearGradient>",
        f'    <clipPath id="card-clip"><rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" /></clipPath>',
        '    <radialGradient id="city-glow" cx="50%" cy="52%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.16" />',
        f'      <stop offset="70%" stop-color="{t["primary"]}" stop-opacity="0.04" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#outer-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        '  <ellipse cx="600" cy="315" rx="520" ry="185" fill="url(#city-glow)">',
        '    <animate attributeName="opacity" values="0.7;1;0.7" dur="5s" repeatCount="indefinite" />',
        "  </ellipse>",
        "",
        "  <!-- Header & Legend -->",
        f'  <text x="48" y="48" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="24" font-weight="700">The city I built this year</text>',
        f'  <text x="48" y="72" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">Every contribution adds a building · height = √contributions · 3D isometric view</text>',
        "",
        "  <!-- Intensity Legend Pill (Top Right) -->",
        f'  <rect x="908" y="26" width="244" height="30" rx="8" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'  <text x="954" y="45" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">Less</text>',
        f'  <rect x="964" y="35" width="14" height="12" rx="3" fill="{t["city_empty"]}" stroke="{t["border"]}" stroke-width="0.6" />',
    ]

    for idx, lvl_colors in enumerate(t["city_levels"]):
        lx = 984 + idx * 20
        parts.append(f'  <rect x="{lx}" y="36" width="14" height="12" rx="3" fill="{lvl_colors[0]}" />')

    parts.extend([
        f'  <text x="1090" y="45" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">More</text>',
        "",
        "  <!-- Subtle Isometric Blueprint Floor Grid -->",
        '  <g opacity="0.14">',
    ])

    for g_u in range(-28, 30, 4):
        gp1 = _iso_rotate_project(g_u, -12.0, 0.0, cx_screen, cy_screen, tile_w, tile_h)
        gp2 = _iso_rotate_project(g_u, 12.0, 0.0, cx_screen, cy_screen, tile_w, tile_h)
        parts.append(f'    <line x1="{gp1[0]:.1f}" y1="{gp1[1]:.1f}" x2="{gp2[0]:.1f}" y2="{gp2[1]:.1f}" stroke="{t["border"]}" stroke-width="0.8" />')
    for g_v in range(-12, 14, 3):
        gp1 = _iso_rotate_project(-28.0, g_v, 0.0, cx_screen, cy_screen, tile_w, tile_h)
        gp2 = _iso_rotate_project(28.0, g_v, 0.0, cx_screen, cy_screen, tile_w, tile_h)
        parts.append(f'    <line x1="{gp1[0]:.1f}" y1="{gp1[1]:.1f}" x2="{gp2[0]:.1f}" y2="{gp2[1]:.1f}" stroke="{t["border"]}" stroke-width="0.8" />')

    parts.extend([
        "  </g>",
        "  <!-- Subtle Diagonal Blueprint Crosshairs -->",
        f'  <line x1="210" y1="185" x2="990" y2="435" stroke="{t["accent"]}" stroke-width="0.8" opacity="0.16" />',
        f'  <line x1="360" y1="455" x2="840" y2="165" stroke="{t["accent"]}" stroke-width="0.8" opacity="0.16" />',
        "",
        "  <!-- Animated Isometric Base Platform -->",
        f'  <polygon points="{slab_0}" fill="{t["surface"]}" stroke="{t["accent"]}" stroke-width="1.2" stroke-opacity="0.55">',
        f'    <animate attributeName="points" values="{slab_vals}" keyTimes="0;0.10;0.30;0.50;0.70;0.88;1" dur="13s" begin="0s" repeatCount="indefinite" />',
        "  </polygon>",
    ])

    if not calendar or not calendar.get("weeks"):
        for week in range(53):
            for day in range(7):
                u, v = week - 26.0, day - 3.0
                p1 = _iso_rotate_project(u - 0.45, v - 0.45, 0.0, cx_screen, cy_screen, tile_w, tile_h)
                p2 = _iso_rotate_project(u + 0.45, v - 0.45, 0.0, cx_screen, cy_screen, tile_w, tile_h)
                p3 = _iso_rotate_project(u + 0.45, v + 0.45, 0.0, cx_screen, cy_screen, tile_w, tile_h)
                p4 = _iso_rotate_project(u - 0.45, v + 0.45, 0.0, cx_screen, cy_screen, tile_w, tile_h)
                pts = f"{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f} {p4[0]:.1f},{p4[1]:.1f}"
                parts.append(
                    f'  <polygon points="{pts}" fill="{t["city_empty"]}" stroke="{t["border"]}" stroke-width="0.4" opacity="0.55" />'
                )

        parts.extend([
            f'  <rect x="310" y="255" width="580" height="86" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5" />',
            f'  <text x="600" y="291" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="14" font-weight="700">AWAITING LIVE GITHUB CONTRIBUTION DATA</text>',
            f'  <text x="600" y="317" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">Run scripts/generate.py with GITHUB_TOKEN or trigger GitHub Actions to build the city.</text>',
        ])
    else:
        weeks = calendar["weeks"][-53:]
        all_counts = [
            int(d.get("contributionCount", 0))
            for wk in weeks
            for d in wk.get("contributionDays", [])
        ]
        max_count = max(all_counts) if all_counts else 1
        max_building_h = 74.0
        min_building_h = 6.0

        # Clean horizontal month timeline bar below the 3D city (never clipped by rotation)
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

        parts.append(f'  <line x1="250" y1="478" x2="950" y2="478" stroke="{t["border"]}" stroke-width="1" />')
        for w_idx, m in seen_months:
            mx = 260.0 + (w_idx / max(len(weeks) - 1, 1)) * 680.0
            parts.extend([
                f'  <circle cx="{mx:.1f}" cy="478" r="2" fill="{t["accent"]}" />',
                f'  <text x="{mx:.1f}" y="494" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">{esc(m)}</text>',
            ])

        # Render back-to-front by (week + day)
        cells: list[tuple[int, int, int]] = []
        for w_idx, wk in enumerate(weeks):
            for d_obj in wk.get("contributionDays", []):
                d_idx = int(d_obj.get("weekday", 0))
                cnt = int(d_obj.get("contributionCount", 0))
                cells.append((w_idx, d_idx, cnt))
        cells.sort(key=lambda item: (item[0] + item[1], item[0]))

        for w_idx, d_idx, cnt in cells:
            u = w_idx - 26.0
            v = d_idx - 3.0
            if cnt <= 0:
                p1 = _iso_rotate_project(u - 0.43, v - 0.43, 0.0, cx_screen, cy_screen, tile_w, tile_h)
                p2 = _iso_rotate_project(u + 0.43, v - 0.43, 0.0, cx_screen, cy_screen, tile_w, tile_h)
                p3 = _iso_rotate_project(u + 0.43, v + 0.43, 0.0, cx_screen, cy_screen, tile_w, tile_h)
                p4 = _iso_rotate_project(u - 0.43, v + 0.43, 0.0, cx_screen, cy_screen, tile_w, tile_h)
                pts = f"{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f} {p4[0]:.1f},{p4[1]:.1f}"
                parts.append(
                    f'  <polygon points="{pts}" fill="{t["city_empty"]}" stroke="{t["border"]}" stroke-width="0.35" opacity="0.45" />'
                )
            else:
                lvl = _level_index(cnt, max_count)
                top_c, left_c, right_c = t["city_levels"][lvl]
                bh = min_building_h + (math.sqrt(cnt) / math.sqrt(max(max_count, 1))) * max_building_h
                rise_delay = w_idx * 0.024
                parts.extend(
                    _draw_animated_iso_prism(
                        u,
                        v,
                        0.43,
                        bh,
                        cx_screen,
                        cy_screen,
                        tile_w,
                        tile_h,
                        top_c,
                        left_c,
                        right_c,
                        t["bg"],
                        rise_delay=rise_delay,
                        animate_beacon=(lvl >= 3),
                        beacon_color=t["accent"],
                    )
                )

        # Chamfered Sci-Fi HUD Telemetry Dock (matching reference mockup)
        peak = calendar.get("peak_day", {})
        peak_count = peak.get("count", 0)
        peak_date = peak.get("date", "N/A")
        active_days = int(calendar["active_days"])
        year_pct = min(100, round((active_days / 365.0) * 100))

        dx, dy, dw, dh = 46, 504, 1108, 100
        ch = 14
        dock_pts = (
            f"{dx + ch},{dy} {dx + dw - ch},{dy} {dx + dw},{dy + ch} "
            f"{dx + dw},{dy + dh - ch} {dx + dw - ch},{dy + dh} {dx + ch},{dy + dh} "
            f"{dx},{dy + dh - ch} {dx},{dy + ch}"
        )
        parts.extend([
            f'  <polygon points="{dock_pts}" fill="url(#hud-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
            f'  <path d="M {dx - 8} {dy + 22} V {dy + 78}" stroke="{t["border"]}" stroke-width="1.5" />',
            f'  <path d="M {dx + dw + 8} {dy + 22} V {dy + 78}" stroke="{t["border"]}" stroke-width="1.5" />',
            f'  <line x1="{dx + 32}" y1="{dy}" x2="{dx + 160}" y2="{dy}" stroke="{t["accent"]}" stroke-width="2.5" />',
            f'  <line x1="{dx + dw - 160}" y1="{dy}" x2="{dx + dw - 32}" y2="{dy}" stroke="{t["accent"]}" stroke-width="2.5" />',
            f'  <line x1="{dx + 32}" y1="{dy + dh}" x2="{dx + 160}" y2="{dy + dh}" stroke="{t["accent"]}" stroke-width="2.5" />',
            f'  <line x1="{dx + dw - 160}" y1="{dy + dh}" x2="{dx + dw - 32}" y2="{dy + dh}" stroke="{t["accent"]}" stroke-width="2.5" />',
        ])

        col_w = dw / 5.0
        for sep_idx in range(1, 5):
            sx = dx + sep_idx * col_w
            parts.append(
                f'  <line x1="{sx:.1f}" y1="{dy + 14}" x2="{sx:.1f}" y2="{dy + dh - 14}" stroke="{t["text_secondary"]}" stroke-width="1" stroke-opacity="0.18" />'
            )

        recent_weeks = weeks[-12:]
        wk_totals = [
            sum(int(d.get("contributionCount", 0)) for d in wk.get("contributionDays", []))
            for wk in recent_weeks
        ]
        max_wk = max(wk_totals) if wk_totals and max(wk_totals) > 0 else 1

        # Col 1: Total Contributions (cyan 28px) + larger sparkline
        c1x = dx + 20
        parts.extend([
            f'  <rect x="{dx}" y="{dy + 20}" width="3" height="{dh - 40}" fill="{t["accent"]}" />',
            f'  <text x="{c1x}" y="{dy + 26}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0">TOTAL CONTRIBUTIONS</text>',
            f'  <text x="{c1x}" y="{dy + 60}" fill="{t["accent"]}" font-family="{FONT_SANS}" font-size="28" font-weight="700">{esc(format_number(calendar["total_contributions"]))}</text>',
            f'  <text x="{c1x}" y="{dy + 82}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">past 12 months · annual volume</text>',
            f'  <path d="M{c1x + 174} {dy + 25} L{c1x + 178} {dy + 21} L{c1x + 181} {dy + 23} L{c1x + 186} {dy + 17}" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round" />',
        ])
        for b_idx, w_val in enumerate(wk_totals):
            bh = max(4.0, (w_val / max_wk) * 26.0)
            bx = c1x + 110 + b_idx * 6.5
            by = dy + 62 - bh
            parts.append(f'  <rect x="{bx:.1f}" y="{by:.1f}" width="4" height="{bh:.1f}" rx="1" fill="{t["accent"]}" opacity="0.88" />')

        # Col 2: Active Days (28px) + larger progress bar + calendar icon
        c2x = dx + col_w + 20
        bar_fill_w = max(4.0, (year_pct / 100.0) * 72.0)
        parts.extend([
            f'  <text x="{c2x:.1f}" y="{dy + 26}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0">ACTIVE DAYS</text>',
            f'  <text x="{c2x:.1f}" y="{dy + 60}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="28" font-weight="700">{active_days}</text>',
            f'  <text x="{c2x:.1f}" y="{dy + 82}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">days with activity</text>',
            f'  <rect x="{c2x + 104:.1f}" y="{dy + 50}" width="72" height="6" rx="3" fill="{t["surface_elevated"]}" />',
            f'  <rect x="{c2x + 104:.1f}" y="{dy + 50}" width="{bar_fill_w:.1f}" height="6" rx="3" fill="{t["secondary"]}" />',
            f'  <text x="{c2x + 176:.1f}" y="{dy + 82}" text-anchor="end" fill="{t["secondary"]}" font-family="{FONT_MONO}" font-size="10.5">{year_pct}% year</text>',
            f'  <g transform="translate({c2x + 174:.1f}, {dy + 15})"><rect x="0" y="1" width="12" height="11" rx="2" fill="none" stroke="{t["secondary"]}" stroke-width="1.3" opacity="0.8" /><line x1="0" y1="5" x2="12" y2="5" stroke="{t["secondary"]}" stroke-width="1" opacity="0.8" /></g>',
        ])

        # Col 3: Longest Streak (28px) + star icon
        c3x = dx + col_w * 2 + 20
        parts.extend([
            f'  <text x="{c3x:.1f}" y="{dy + 26}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0">LONGEST STREAK</text>',
            f'  <text x="{c3x:.1f}" y="{dy + 60}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="28" font-weight="700">{calendar["longest_streak"]}d</text>',
            f'  <text x="{c3x:.1f}" y="{dy + 82}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">consecutive days</text>',
            f'  <polygon points="{c3x + 178:.1f},{dy + 15} {c3x + 180:.1f},{dy + 19.5} {c3x + 184:.1f},{dy + 20} {c3x + 181:.1f},{dy + 23} {c3x + 182:.1f},{dy + 27} {c3x + 178:.1f},{dy + 25} {c3x + 174:.1f},{dy + 27} {c3x + 175:.1f},{dy + 23} {c3x + 172:.1f},{dy + 20} {c3x + 176:.1f},{dy + 19.5}" fill="none" stroke="{t["secondary"]}" stroke-width="1.3" opacity="0.8" />',
        ])

        # Col 4: Current Streak (28px) + pulsing cyan target
        c4x = dx + col_w * 3 + 20
        parts.extend([
            f'  <text x="{c4x:.1f}" y="{dy + 26}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0">CURRENT STREAK</text>',
            f'  <text x="{c4x:.1f}" y="{dy + 60}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="28" font-weight="700">{calendar["current_streak"]}d</text>',
            f'  <text x="{c4x:.1f}" y="{dy + 82}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">active momentum</text>',
            f'  <circle cx="{c4x + 178:.1f}" cy="{dy + 21}" r="5.5" fill="none" stroke="{t["accent"]}" stroke-width="1.4" />',
            f'  <circle cx="{c4x + 178:.1f}" cy="{dy + 21}" r="2.4" fill="{t["accent"]}"><animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" /></circle>',
        ])

        # Col 5: Most Active Day (26px) + cyan trend sparkline
        c5x = dx + col_w * 4 + 20
        parts.extend([
            f'  <text x="{c5x:.1f}" y="{dy + 26}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="1.0">MOST ACTIVE DAY</text>',
            f'  <text x="{c5x:.1f}" y="{dy + 60}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="26" font-weight="700">{peak_count} contribs</text>',
            f'  <text x="{c5x:.1f}" y="{dy + 82}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">peak on {esc(peak_date)}</text>',
            f'  <path d="M{c5x + 172:.1f} {dy + 25} L{c5x + 176:.1f} {dy + 21} L{c5x + 179:.1f} {dy + 23} L{c5x + 184:.1f} {dy + 17}" fill="none" stroke="{t["accent"]}" stroke-width="1.6" stroke-linecap="round" />',
        ])

        period = f"{calendar.get('start_date', '')} → {calendar.get('end_date', '')}"
        parts.append(
            f'  <text x="1152" y="72" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">{esc(period)} · updated {esc(fetched_at)}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
