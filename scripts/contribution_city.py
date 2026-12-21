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

    def poly(flat_pts: str, p0: str, pp: str, pn: str, fill: str) -> str:
        # Seamless loop: flat -> rise -> sway +10 -> center -> sway -10 -> center -> shrink to flat
        vals = f"{flat_pts}; {p0}; {pp}; {p0}; {pn}; {p0}; {flat_pts}"
        return (
            f'  <polygon points="{p0}" fill="{fill}">'
            f'<animate attributeName="points" values="{vals}" keyTimes="{key_times}" dur="{cycle_dur}" begin="0s" repeatCount="indefinite" />'
            f"</polygon>"
        )

    lines = [
        poly(l_flat, l_0, l_p, l_n, left_color),
        poly(r_flat, r_0, r_p, r_n, right_color),
        poly(t_flat, t_0, t_p, t_n, top_color),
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
    w, h = 1200, 600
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
        '    <radialGradient id="city-glow" cx="50%" cy="52%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.16" />',
        f'      <stop offset="70%" stop-color="{t["primary"]}" stop-opacity="0.04" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2" />',
        '  <ellipse cx="600" cy="315" rx="520" ry="185" fill="url(#city-glow)">',
        '    <animate attributeName="opacity" values="0.7;1;0.7" dur="5s" repeatCount="indefinite" />',
        "  </ellipse>",
        "",
        "  <!-- Header & Legend -->",
        f'  <text x="48" y="48" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="24" font-weight="700">The city I built this year</text>',
        f'  <text x="48" y="72" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">Every contribution adds a building · height = √contributions · 3D isometric view</text>',
        "",
        "  <!-- Intensity Legend (Top Right) -->",
        f'  <text x="954" y="46" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">Less</text>',
        f'  <rect x="964" y="36" width="14" height="12" rx="3" fill="{t["city_empty"]}" stroke="{t["border"]}" stroke-width="0.6" />',
    ]

    for idx, lvl_colors in enumerate(t["city_levels"]):
        lx = 984 + idx * 20
        parts.append(f'  <rect x="{lx}" y="36" width="14" height="12" rx="3" fill="{lvl_colors[0]}" />')

    parts.extend([
        f'  <text x="1090" y="46" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11">More</text>',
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

        # Animated Telemetry HUD Cards
        peak = calendar.get("peak_day", {})
        peak_count = peak.get("count", 0)
        peak_date = peak.get("date", "N/A")
        hud_items = [
            (
                "TOTAL CONTRIBUTIONS",
                format_number(calendar["total_contributions"]),
                "past 12 months",
                t["accent"],
                '<path d="M2 10 L5 6 L8 8 L12 3" fill="none" stroke="COLOR" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" /><circle cx="12" cy="3" r="1.6" fill="COLOR" />',
            ),
            (
                "ACTIVE DAYS",
                str(calendar["active_days"]),
                "days with activity",
                t["secondary"],
                '<rect x="2" y="3" width="10" height="9" rx="2" fill="none" stroke="COLOR" stroke-width="1.4" /><line x1="2" y1="6" x2="12" y2="6" stroke="COLOR" stroke-width="1.2" /><circle cx="5.5" cy="9" r="1" fill="COLOR" /><circle cx="8.5" cy="9" r="1" fill="COLOR" />',
            ),
            (
                "LONGEST STREAK",
                f"{calendar['longest_streak']}d",
                "consecutive days",
                t["purple"],
                '<polygon points="7,1 9,5.5 13,6 10,9 11,13 7,11 3,13 4,9 1,6 5,5.5" fill="none" stroke="COLOR" stroke-width="1.3" stroke-linejoin="round" />',
            ),
            (
                "CURRENT STREAK",
                f"{calendar['current_streak']}d",
                "active momentum",
                t["success"],
                '<circle cx="7" cy="7" r="4.5" fill="none" stroke="COLOR" stroke-width="1.4" /><circle cx="7" cy="7" r="2" fill="COLOR"><animate attributeName="opacity" values="0.35;1;0.35" dur="2s" repeatCount="indefinite" /></circle>',
            ),
            (
                "MOST ACTIVE DAY",
                f"{peak_count} contribs",
                peak_date,
                t["primary"],
                '<path d="M7 1.5 L8.4 5.6 L12.5 7 L8.4 8.4 L7 12.5 L5.6 8.4 L1.5 7 L5.6 5.6 Z" fill="COLOR" />',
            ),
        ]
        card_w = 212
        card_h = 74
        card_y = 504
        start_x = 46
        for idx, (label, val, sub, color, icon_raw) in enumerate(hud_items):
            cx = start_x + idx * (card_w + 12)
            icon_svg = icon_raw.replace("COLOR", color)
            clip_id = f"hud-clip-{idx}"
            delay = idx * 0.45
            parts.extend([
                f'  <clipPath id="{clip_id}"><rect x="{cx}" y="{card_y}" width="{card_w}" height="{card_h}" rx="12" /></clipPath>',
                f'  <rect x="{cx}" y="{card_y}" width="{card_w}" height="{card_h}" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.3" />',
                f'  <rect x="{cx}" y="{card_y}" width="{card_w}" height="3.5" rx="2" fill="{color}" opacity="0.85" />',
                f'  <g clip-path="url(#{clip_id})">',
                f'    <rect x="{cx - 50}" y="{card_y}" width="44" height="{card_h}" fill="{color}" opacity="0.06">',
                f'      <animate attributeName="x" values="{cx - 50};{cx + card_w + 20};{cx + card_w + 20}" keyTimes="0;0.45;1" dur="6s" begin="{delay:.2f}s" repeatCount="indefinite" />',
                "    </rect>",
                "  </g>",
                f'  <rect x="{cx + card_w - 30}" y="{card_y + 11}" width="20" height="20" rx="6" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="0.9" />',
                f'  <g transform="translate({cx + card_w - 27}, {card_y + 14})">{icon_svg}</g>',
                f'  <text x="{cx + 14}" y="{card_y + 24}" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.4">{esc(label)}</text>',
                f'  <text x="{cx + 14}" y="{card_y + 49}" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="19" font-weight="700">{esc(val)}</text>',
                f'  <text x="{cx + 14}" y="{card_y + 65}" fill="{color}" font-family="{FONT_MONO}" font-size="10" opacity="0.9">{esc(sub)}</text>',
            ])

        period = f"{calendar.get('start_date', '')} → {calendar.get('end_date', '')}"
        parts.append(
            f'  <text x="1152" y="72" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">{esc(period)} · updated {esc(fetched_at)}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
