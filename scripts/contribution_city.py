"""Generator for assets/generated/contribution-city-{theme}.svg.

Implements a true isometric projection of GitHub's 53x7 contribution calendar:
  screenX = originX + (week - day) * (tileW / 2)
  screenY = originY + (week + day) * (tileH / 2) - height

Height scaling uses square-root normalization:
  height = min_h + (sqrt(count) / sqrt(max_count)) * max_h
so single spike days do not flatten the rest of the city.
"""

from __future__ import annotations

import math
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open


def _iso_project(
    week: int,
    day: int,
    origin_x: float,
    origin_y: float,
    tile_w: float,
    tile_h: float,
) -> tuple[float, float]:
    sx = origin_x + (week - day) * (tile_w / 2.0)
    sy = origin_y + (week + day) * (tile_h / 2.0)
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


def _draw_iso_prism(
    cx: float,
    cy: float,
    tile_w: float,
    tile_h: float,
    height: float,
    top_color: str,
    left_color: str,
    right_color: str,
    stroke_color: str,
) -> list[str]:
    hw = tile_w / 2.0
    hh = tile_h / 2.0
    # Top diamond corners
    t_top = (cx, cy - hh - height)
    t_right = (cx + hw, cy - height)
    t_bottom = (cx, cy + hh - height)
    t_left = (cx - hw, cy - height)
    # Bottom corners
    b_right = (cx + hw, cy)
    b_bottom = (cx, cy + hh)
    b_left = (cx - hw, cy)

    top_pts = f"{t_top[0]:.1f},{t_top[1]:.1f} {t_right[0]:.1f},{t_right[1]:.1f} {t_bottom[0]:.1f},{t_bottom[1]:.1f} {t_left[0]:.1f},{t_left[1]:.1f}"
    left_pts = f"{t_left[0]:.1f},{t_left[1]:.1f} {t_bottom[0]:.1f},{t_bottom[1]:.1f} {b_bottom[0]:.1f},{b_bottom[1]:.1f} {b_left[0]:.1f},{b_left[1]:.1f}"
    right_pts = f"{t_bottom[0]:.1f},{t_bottom[1]:.1f} {t_right[0]:.1f},{t_right[1]:.1f} {b_right[0]:.1f},{b_right[1]:.1f} {b_bottom[0]:.1f},{b_bottom[1]:.1f}"

    return [
        f'  <polygon points="{left_pts}" fill="{left_color}" stroke="{stroke_color}" stroke-width="0.4" />',
        f'  <polygon points="{right_pts}" fill="{right_color}" stroke="{stroke_color}" stroke-width="0.4" />',
        f'  <polygon points="{top_pts}" fill="{top_color}" stroke="{stroke_color}" stroke-width="0.4" />',
    ]


def render_contribution_city(
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Contribution City SVG (real data or honest awaiting-sync grid)."""
    w, h = 1200, 520
    t = theme
    calendar = (github_data or {}).get("calendar")
    fetched_at = (github_data or {}).get("fetched_at", "Awaiting GitHub API sync")

    parts = [
        svg_open(
            w,
            h,
            "The City I Built This Year — Contribution City",
            "Isometric 3D visualization of GitHub contributions over the past 12 months using square-root height scaling.",
        ),
        "  <defs>",
        '    <radialGradient id="city-glow" cx="50%" cy="52%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.14" />',
        f'      <stop offset="70%" stop-color="{t["primary"]}" stop-opacity="0.04" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        "  </defs>",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="{t["bg"]}" stroke="{t["border"]}" stroke-width="2" />',
        '  <ellipse cx="600" cy="275" rx="500" ry="170" fill="url(#city-glow)" />',
        "",
        "  <!-- Header -->",
        f'  <text x="48" y="50" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="24" font-weight="700">The city I built this year</text>',
        f'  <text x="48" y="74" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14">Every contribution adds another piece to the city · sqrt height scaling</text>',
    ]

    # Isometric grid parameters for 53 weeks x 7 days
    tile_w = 18.0
    tile_h = 9.0
    origin_x = 185.0
    origin_y = 148.0

    if not calendar or not calendar.get("weeks"):
        # Honest empty-state isometric base grid (no fabricated buildings)
        for week in range(53):
            for day in range(7):
                sx, sy = _iso_project(week, day, origin_x, origin_y, tile_w, tile_h)
                hw, hh = tile_w / 2.0, tile_h / 2.0
                pts = f"{sx:.1f},{(sy - hh):.1f} {(sx + hw):.1f},{sy:.1f} {sx:.1f},{(sy + hh):.1f} {(sx - hw):.1f},{sy:.1f}"
                parts.append(
                    f'  <polygon points="{pts}" fill="{t["city_empty"]}" stroke="{t["border"]}" stroke-width="0.4" opacity="0.55" />'
                )

        parts.extend([
            f'  <rect x="310" y="220" width="580" height="86" rx="12" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.5" />',
            f'  <text x="600" y="256" text-anchor="middle" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="14" font-weight="700">AWAITING LIVE GITHUB CONTRIBUTION DATA</text>',
            f'  <text x="600" y="282" text-anchor="middle" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13">Run scripts/generate.py with GITHUB_TOKEN or trigger GitHub Actions to build the city.</text>',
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

        # Render back-to-front by (week + day)
        cells: list[tuple[int, int, int]] = []
        for w_idx, wk in enumerate(weeks):
            for d_obj in wk.get("contributionDays", []):
                d_idx = int(d_obj.get("weekday", 0))
                cnt = int(d_obj.get("contributionCount", 0))
                cells.append((w_idx, d_idx, cnt))
        cells.sort(key=lambda item: (item[0] + item[1], item[0]))

        for w_idx, d_idx, cnt in cells:
            sx, sy = _iso_project(w_idx, d_idx, origin_x, origin_y, tile_w, tile_h)
            if cnt <= 0:
                hw, hh = tile_w / 2.0, tile_h / 2.0
                pts = f"{sx:.1f},{(sy - hh):.1f} {(sx + hw):.1f},{sy:.1f} {sx:.1f},{(sy + hh):.1f} {(sx - hw):.1f},{sy:.1f}"
                parts.append(
                    f'  <polygon points="{pts}" fill="{t["city_empty"]}" stroke="{t["border"]}" stroke-width="0.35" opacity="0.65" />'
                )
            else:
                lvl = _level_index(cnt, max_count)
                top_c, left_c, right_c = t["city_levels"][lvl]
                bh = min_building_h + (math.sqrt(cnt) / math.sqrt(max(max_count, 1))) * max_building_h
                parts.extend(
                    _draw_iso_prism(sx, sy, tile_w * 0.88, tile_h * 0.88, bh, top_c, left_c, right_c, t["bg"])
                )

        # Population / Metrics Footer HUD
        peak = calendar.get("peak_day", {})
        peak_str = f"{peak.get('count', 0)} ({peak.get('date', 'N/A')})"
        hud_items = [
            ("TOTAL CONTRIBUTIONS", format_number(calendar["total_contributions"])),
            ("ACTIVE DAYS", str(calendar["active_days"])),
            ("LONGEST STREAK", f"{calendar['longest_streak']}d"),
            ("CURRENT STREAK", f"{calendar['current_streak']}d"),
            ("MOST ACTIVE DAY", peak_str),
        ]
        card_w = 210
        start_x = 48
        for idx, (label, val) in enumerate(hud_items):
            cx = start_x + idx * (card_w + 13)
            parts.extend([
                f'  <rect x="{cx}" y="422" width="{card_w}" height="62" rx="10" fill="{t["surface"]}" stroke="{t["border"]}" stroke-width="1.2" />',
                f'  <text x="{cx + 14}" y="444" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5" font-weight="600">{esc(label)}</text>',
                f'  <text x="{cx + 14}" y="470" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="17" font-weight="700">{esc(val)}</text>',
            ])

        period = f"{calendar.get('start_date', '')} → {calendar.get('end_date', '')}"
        parts.append(
            f'  <text x="1152" y="50" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="11.5">{esc(period)} · updated {esc(fetched_at)}</text>'
        )

    parts.append("</svg>")
    return "\n".join(parts) + "\n"
