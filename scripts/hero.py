"""Generator for assets/generated/hero-{theme}.svg."""

from __future__ import annotations

import math
import re
from functools import lru_cache
from typing import Any

from svg_utils import FONT_MONO, FONT_SANS, esc, format_number, svg_open

_GW = 260
_GH = 240
_N_TRAVEL = 920
_STAGE_ORIGIN_X = 78
_STAGE_ORIGIN_Y = 50
_PARTICLE_D = "M-.75-.75h1.5v1.5h-1.5z"
_ANIM_DUR = "16.8s"
_ANIM_KEYTIMES_TRAVEL = "0;.178;.25;.428;.5;.678;.75;.928;1"

_TOKEN_RE = re.compile(r"[MmLlHhVvCcSsQqTtZz]|[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?")
_CMD_CHARS = set("MmLlHhVvCcSsQqTtZz")

# Authentic vector compound paths (Font Awesome 6: FaLinux, FaWindows, FaCode, FaPython)
_FA_LINUX_VB = (0.0, 0.0, 448.0, 512.0)
_FA_LINUX_D = (
    "M220.8 123.3c1 .5 1.8 1.7 3 1.7 1.1 0 2.8-.4 2.9-1.5.2-1.4-1.9-2.3-3.2-2.9"
    "-1.7-.7-3.9-1-5.5-.1-.4.2-.8.7-.6 1.1.3 1.3 2.3 1.1 3.4 1.7zm-21.9 1.7"
    "c1.2 0 2-1.2 3-1.7 1.1-.6 3.1-.4 3.5-1.6.2-.4-.2-.9-.6-1.1-1.6-.9-3.8-.6"
    "-5.5.1-1.3.6-3.4 1.5-3.2 2.9.1 1 1.8 1.5 2.8 1.4zM420 403.8c-3.6-4-5.3"
    "-11.6-7.2-19.7-1.8-8.1-3.9-16.8-10.5-22.4-1.3-1.1-2.6-2.1-4-2.9-1.3-.8"
    "-2.7-1.5-4.1-2 9.2-27.3 5.6-54.5-3.7-79.1-11.4-30.1-31.3-56.4-46.5-74.4"
    "-17.1-21.5-33.7-41.9-33.4-72C311.1 85.4 315.7.1 234.8 0 132.4-.2 158 "
    "103.4 156.9 135.2c-1.7 23.4-6.4 41.8-22.5 64.7-18.9 22.5-45.5 58.8-58.1 "
    "96.7-6 17.9-8.8 36.1-6.2 53.3-6.5 5.8-11.4 14.7-16.6 20.2-4.2 4.3-10.3 "
    "5.9-17 8.3s-14 6-18.5 14.5c-2.1 3.9-2.8 8.1-2.8 12.4 0 3.9.6 7.9 1.2 "
    "11.8 1.2 8.1 2.5 15.7.8 20.8-5.2 14.4-5.9 24.4-2.2 31.7 3.8 7.3 11.4 "
    "10.5 20.1 12.3 17.3 3.6 40.8 2.7 59.3 12.5 19.8 10.4 39.9 14.1 55.9 "
    "10.4 11.6-2.6 21.1-9.6 25.9-20.2 12.5-.1 26.3-5.4 48.3-6.6 14.9-1.2 "
    "33.6 5.3 55.1 4.1.6 2.3 1.4 4.6 2.5 6.7v.1c8.3 16.7 23.8 24.3 40.3 23 "
    "16.6-1.3 34.1-11 48.3-27.9 13.6-16.4 36-23.2 50.9-32.2 7.4-4.5 13.4-10.1 "
    "13.9-18.3.4-8.2-4.4-17.3-15.5-29.7zM223.7 87.3c9.8-22.2 34.2-21.8 44-.4 "
    "6.5 14.2 3.6 30.9-4.3 40.4-1.6-.8-5.9-2.6-12.6-4.9 1.1-1.2 3.1-2.7 "
    "3.9-4.6 4.8-11.8-.2-27-9.1-27.3-7.3-.5-13.9 10.8-11.8 23-4.1-2-9.4-3.5"
    "-13-4.4-1-6.9-.3-14.6 2.9-21.8zM183 75.8c10.1 0 20.8 14.2 19.1 33.5-3.5 "
    "1-7.1 2.5-10.2 4.6 1.2-8.9-3.3-20.1-9.6-19.6-8.4.7-9.8 21.2-1.8 28.1 1 "
    ".8 1.9-.2-5.9 5.5-15.6-14.6-10.5-52.1 8.4-52.1zm-13.6 60.7c6.2-4.6 13.6"
    "-10 14.1-10.5 4.7-4.4 13.5-14.2 27.9-14.2 7.1 0 15.6 2.3 25.9 8.9 6.3 "
    "4.1 11.3 4.4 22.6 9.3 8.4 3.5 13.7 9.7 10.5 18.2-2.6 7.1-11 14.4-22.7 "
    "18.1-11.1 3.6-19.8 16-38.2 14.9-3.9-.2-7-1-9.6-2.1-8-3.5-12.2-10.4-20"
    "-15-8.6-4.8-13.2-10.4-14.7-15.3-1.4-4.9 0-9 4.2-12.3zm3.3 334c-2.7 35.1"
    "-43.9 34.4-75.3 18-29.9-15.8-68.6-6.5-76.5-21.9-2.4-4.7-2.4-12.7 2.6"
    "-26.4v-.2c2.4-7.6.6-16-.6-23.9-1.2-7.8-1.8-15 .9-20 3.5-6.7 8.5-9.1 "
    "14.8-11.3 10.3-3.7 11.8-3.4 19.6-9.9 5.5-5.7 9.5-12.9 14.3-18 5.1-5.5 "
    "10-8.1 17.7-6.9 8.1 1.2 15.1 6.8 21.9 16l19.6 35.6c9.5 19.9 43.1 48.4 "
    "41 68.9zm-1.4-25.9c-4.1-6.6-9.6-13.6-14.4-19.6 7.1 0 14.2-2.2 16.7-8.9 "
    "2.3-6.2 0-14.9-7.4-24.9-13.5-18.2-38.3-32.5-38.3-32.5-13.5-8.4-21.1"
    "-18.7-24.6-29.9s-3-23.3-.3-35.2c5.2-22.9 18.6-45.2 27.2-59.2 2.3-1.7.8 "
    "3.2-8.7 20.8-8.5 16.1-24.4 53.3-2.6 82.4.6-20.7 5.5-41.8 13.8-61.5 "
    "12-27.4 37.3-74.9 39.3-112.7 1.1.8 4.6 3.2 6.2 4.1 4.6 2.7 8.1 6.7 "
    "12.6 10.3 12.4 10 28.5 9.2 42.4 1.2 6.2-3.5 11.2-7.5 15.9-9 9.9-3.1 "
    "17.8-8.6 22.3-15 7.7 30.4 25.7 74.3 37.2 95.7 6.1 11.4 18.3 35.5 23.6 "
    "64.6 3.3-.1 7 .4 10.9 1.4 13.8-35.7-11.7-74.2-23.3-84.9-4.7-4.6-4.9"
    "-6.6-2.6-6.5 12.6 11.2 29.2 33.7 35.2 59 2.8 11.6 3.3 23.7.4 35.7 16.4 "
    "6.8 35.9 17.9 30.7 34.8-2.2-.1-3.2 0-4.2 0 3.2-10.1-3.9-17.6-22.8-26.1"
    "-19.6-8.6-36-8.6-38.3 12.5-12.1 4.2-18.3 14.7-21.4 27.3-2.8 11.2-3.6 "
    "24.7-4.4 39.9-.5 7.7-3.6 18-6.8 29-32.1 22.9-76.7 32.9-114.3 7.2zm257.4"
    "-11.5c-.9 16.8-41.2 19.9-63.2 46.5-13.2 15.7-29.4 24.4-43.6 25.5s-26.5"
    "-4.8-33.7-19.3c-4.7-11.1-2.4-23.1 1.1-36.3 3.7-14.2 9.2-28.8 9.9-40.6.8"
    "-15.2 1.7-28.5 4.2-38.7 2.6-10.3 6.6-17.2 13.7-21.1.3-.2.7-.3 1-.5.8 "
    "13.2 7.3 26.6 18.8 29.5 12.6 3.3 30.7-7.5 38.4-16.3 9-.3 15.7-.9 22.6 "
    "5.1 9.9 8.5 7.1 30.3 17.1 41.6 10.6 11.6 14 19.5 13.7 24.6zM173.3 148.7"
    "c2 1.9 4.7 4.5 8 7.1 6.6 5.2 15.8 10.6 27.3 10.6 11.6 0 22.5-5.9 31.8"
    "-10.8 4.9-2.6 10.9-7 14.8-10.4s5.9-6.3 3.1-6.6-2.6 2.6-6 5.1c-4.4 3.2"
    "-9.7 7.4-13.9 9.8-7.4 4.2-19.5 10.2-29.9 10.2s-18.7-4.8-24.9-9.7c-3.1"
    "-2.5-5.7-5-7.7-6.9-1.5-1.4-1.9-4.6-4.3-4.9-1.4-.1-1.8 3.7 1.7 6.5z"
)

_FA_WINDOWS_VB = (0.0, 0.0, 448.0, 512.0)
_FA_WINDOWS_D = (
    "M0 93.7l183.6-25.3v177.4H0V93.7zm0 324.6l183.6 25.3V268.4H0v149.9zm"
    "203.8 28L448 480V268.4H203.8v177.9zm0-380.6v180.1H448V32L203.8 65.7z"
)

_FA_CODE_VB = (0.0, 0.0, 640.0, 512.0)
_FA_CODE_D = (
    "M392.8 1.2c-17-4.9-34.7 5-39.6 22l-128 448c-4.9 17 5 34.7 22 39.6s34.7-5 "
    "39.6-22l128-448c4.9-17-5-34.7-22-39.6zm80.6 120.1c-12.5 12.5-12.5 32.8 0 "
    "45.3L562.7 256l-89.4 89.4c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0"
    "l112-112c12.5-12.5 12.5-32.8 0-45.3l-112-112c-12.5-12.5-32.8-12.5-45.3 "
    "0zm-306.7 0c-12.5-12.5-32.8-12.5-45.3 0l-112 112c-12.5 12.5-12.5 32.8 0 "
    "45.3l112 112c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256l89.4"
    "-89.4c12.5-12.5 12.5-32.8 0-45.3z"
)

_FA_PYTHON_VB = (0.0, 0.0, 448.0, 512.0)
_FA_PYTHON_BOT_D = (
    "M439.8 200.5c-7.7-30.9-22.3-54.2-53.4-54.2h-40.1v47.4c0 36.8-31.2 67.8"
    "-66.8 67.8H172.7c-29.2 0-53.4 25-53.4 54.3v101.8c0 29 25.2 46 53.4 54.3 "
    "33.8 9.9 66.3 11.7 106.8 0 26.9-7.8 53.4-23.5 53.4-54.3v-40.7H226.2"
    "v-13.6h160.2c31.1 0 42.6-21.7 53.4-54.2 11.2-33.5 10.7-65.7 0-108.6z"
    "M286.2 404c11.1 0 20.1 9.1 20.1 20.3 0 11.3-9 20.4-20.1 20.4-11 0-20.1"
    "-9.2-20.1-20.4.1-11.3 9.1-20.3 20.1-20.3z"
)
_FA_PYTHON_TOP_D = (
    "M167.8 248.1h106.8c29.7 0 53.4"
    "-24.5 53.4-54.3V91.9c0-29-24.4-50.7-53.4-55.6-35.8-5.9-74.7-5.6-106.8.1"
    "-45.2 8-53.4 24.7-53.4 55.6v40.7h106.9v13.6h-147c-31.1 0-58.3 18.7-66.8 "
    "54.2-9.8 40.7-10.2 66.1 0 108.6 7.6 31.6 25.7 54.2 56.8 54.2H101v-48.8"
    "c0-35.3 30.5-66.4 66.8-66.4zm-6.7-142.6c-11.1 0-20.1-9.1-20.1-20.3.1"
    "-11.3 9-20.4 20.1-20.4 11 0 20.1 9.2 20.1 20.4s-9 20.3-20.1 20.3z"
)


def _clamp(v: float, lo: float, hi: float) -> float:
    return lo if v < lo else (hi if v > hi else v)


def _parse_svg_path_to_polygons(d: str, bezier_steps: int = 16) -> list[list[tuple[float, float]]]:
    """Flatten an SVG path string (M/L/H/V/C/S/Z) into closed polygon rings."""
    tokens = _TOKEN_RE.findall(d)
    polys: list[list[tuple[float, float]]] = []
    cur_poly: list[tuple[float, float]] | None = None
    i = 0
    cmd = ""
    cx = cy = 0.0
    sx = sy = 0.0
    prev_cmd = ""
    prev_x2 = prev_y2 = 0.0

    def next_num() -> float:
        nonlocal i
        val = float(tokens[i])
        i += 1
        return val

    def close_current() -> None:
        nonlocal cur_poly
        if cur_poly is not None and len(cur_poly) >= 3:
            polys.append(cur_poly)
        cur_poly = None

    while i < len(tokens):
        tok = tokens[i]
        if len(tok) == 1 and tok in _CMD_CHARS:
            cmd = tok
            i += 1
        elif not cmd:
            raise ValueError(f"Unexpected token before command: {tok}")

        if cmd in ("M", "m"):
            close_current()
            x, y = next_num(), next_num()
            if cmd == "m":
                cx += x
                cy += y
            else:
                cx, cy = x, y
            sx, sy = cx, cy
            cur_poly = [(cx, cy)]
            prev_cmd = cmd
            cmd = "l" if cmd == "m" else "L"
        elif cmd in ("L", "l"):
            x, y = next_num(), next_num()
            if cmd == "l":
                cx += x
                cy += y
            else:
                cx, cy = x, y
            if cur_poly is None:
                cur_poly = [(sx, sy)]
            cur_poly.append((cx, cy))
            prev_cmd = cmd
        elif cmd in ("H", "h"):
            x = next_num()
            cx = cx + x if cmd == "h" else x
            if cur_poly is None:
                cur_poly = [(sx, sy)]
            cur_poly.append((cx, cy))
            prev_cmd = cmd
        elif cmd in ("V", "v"):
            y = next_num()
            cy = cy + y if cmd == "v" else y
            if cur_poly is None:
                cur_poly = [(sx, sy)]
            cur_poly.append((cx, cy))
            prev_cmd = cmd
        elif cmd in ("C", "c"):
            x1a, y1a = next_num(), next_num()
            x2a, y2a = next_num(), next_num()
            xa, ya = next_num(), next_num()
            x0, y0 = cx, cy
            if cmd == "c":
                x1, y1 = x0 + x1a, y0 + y1a
                x2, y2 = x0 + x2a, y0 + y2a
                x3, y3 = x0 + xa, y0 + ya
            else:
                x1, y1 = x1a, y1a
                x2, y2 = x2a, y2a
                x3, y3 = xa, ya
            if cur_poly is None:
                cur_poly = [(x0, y0)]
            for s in range(1, bezier_steps + 1):
                t = s / bezier_steps
                mt = 1.0 - t
                bx = mt * mt * mt * x0 + 3.0 * mt * mt * t * x1 + 3.0 * mt * t * t * x2 + t * t * t * x3
                by = mt * mt * mt * y0 + 3.0 * mt * mt * t * y1 + 3.0 * mt * t * t * y2 + t * t * t * y3
                cur_poly.append((bx, by))
            prev_x2, prev_y2 = x2, y2
            cx, cy = x3, y3
            prev_cmd = cmd
        elif cmd in ("S", "s"):
            x2a, y2a = next_num(), next_num()
            xa, ya = next_num(), next_num()
            x0, y0 = cx, cy
            if prev_cmd in ("C", "c", "S", "s"):
                x1, y1 = 2.0 * x0 - prev_x2, 2.0 * y0 - prev_y2
            else:
                x1, y1 = x0, y0
            if cmd == "s":
                x2, y2 = x0 + x2a, y0 + y2a
                x3, y3 = x0 + xa, y0 + ya
            else:
                x2, y2 = x2a, y2a
                x3, y3 = xa, ya
            if cur_poly is None:
                cur_poly = [(x0, y0)]
            for s in range(1, bezier_steps + 1):
                t = s / bezier_steps
                mt = 1.0 - t
                bx = mt * mt * mt * x0 + 3.0 * mt * mt * t * x1 + 3.0 * mt * t * t * x2 + t * t * t * x3
                by = mt * mt * mt * y0 + 3.0 * mt * mt * t * y1 + 3.0 * mt * t * t * y2 + t * t * t * y3
                cur_poly.append((bx, by))
            prev_x2, prev_y2 = x2, y2
            cx, cy = x3, y3
            prev_cmd = cmd
        elif cmd in ("Z", "z"):
            close_current()
            cx, cy = sx, sy
            prev_cmd = cmd
            cmd = ""
        else:
            raise ValueError(f"Unsupported SVG path command: {cmd}")

    close_current()
    return polys


def _rasterize_even_odd(
    polys: list[list[tuple[float, float]]],
    vb: tuple[float, float, float, float],
    gw: int,
    gh: int,
    target_w: float,
    target_h: float,
) -> list[list[bool]]:
    """Scanline-rasterize polygons onto a gw x gh boolean mask using the even-odd rule."""
    vx, vy, vw, vh = vb
    scale = min(target_w / vw, target_h / vh)
    off_x = (gw - vw * scale) * 0.5 - vx * scale
    off_y = (gh - vh * scale) * 0.5 - vy * scale

    edges: list[tuple[float, float, float, float]] = []
    for poly in polys:
        n = len(poly)
        for idx in range(n):
            p0 = poly[idx]
            p1 = poly[(idx + 1) % n]
            y0 = p0[1] * scale + off_y
            y1 = p1[1] * scale + off_y
            if y0 == y1:
                continue
            x0 = p0[0] * scale + off_x
            x1 = p1[0] * scale + off_x
            if y0 < y1:
                edges.append((x0, y0, x1, y1))
            else:
                edges.append((x1, y1, x0, y0))

    mask = [[False] * gw for _ in range(gh)]
    for y in range(gh):
        py = y + 0.5
        xs: list[float] = []
        for x0, y0, x1, y1 in edges:
            if y0 <= py < y1:
                xs.append(x0 + ((py - y0) / (y1 - y0)) * (x1 - x0))
        xs.sort()
        row = mask[y]
        for k in range(0, len(xs) - 1, 2):
            start = max(0, math.ceil(xs[k] - 0.5))
            end = min(gw - 1, math.floor(xs[k + 1] - 0.5))
            for x in range(start, end + 1):
                row[x] = True
    return mask


def _chamfer_distance(mask: list[list[bool]]) -> list[list[float]]:
    """Compute a 2-pass Chamfer distance-to-boundary transform for a boolean mask."""
    gh = len(mask)
    gw = len(mask[0])
    inf = 1e6
    dist = [[0.0] * gw for _ in range(gh)]

    for y in range(gh):
        for x in range(gw):
            if not mask[y][x]:
                continue
            edge = False
            for dy in (-1, 0, 1):
                if edge:
                    break
                for dx in (-1, 0, 1):
                    if dx == 0 and dy == 0:
                        continue
                    ny, nx = y + dy, x + dx
                    if ny < 0 or ny >= gh or nx < 0 or nx >= gw or not mask[ny][nx]:
                        edge = True
                        break
            dist[y][x] = 1.0 if edge else inf

    for y in range(gh):
        for x in range(gw):
            d = dist[y][x]
            if d <= 1.0:
                continue
            if y > 0:
                d = min(d, dist[y - 1][x] + 1.0)
            if x > 0:
                d = min(d, dist[y][x - 1] + 1.0)
            if y > 0 and x > 0:
                d = min(d, dist[y - 1][x - 1] + 1.4)
            if y > 0 and x + 1 < gw:
                d = min(d, dist[y - 1][x + 1] + 1.4)
            dist[y][x] = d

    for y in range(gh - 1, -1, -1):
        for x in range(gw - 1, -1, -1):
            d = dist[y][x]
            if d <= 1.0:
                continue
            if y + 1 < gh:
                d = min(d, dist[y + 1][x] + 1.0)
            if x + 1 < gw:
                d = min(d, dist[y][x + 1] + 1.0)
            if y + 1 < gh and x + 1 < gw:
                d = min(d, dist[y + 1][x + 1] + 1.4)
            if y + 1 < gh and x > 0:
                d = min(d, dist[y + 1][x - 1] + 1.4)
            dist[y][x] = d

    return dist


def _flood_exterior(mask: list[list[bool]]) -> list[list[bool]]:
    """Return True for all background pixels reachable from the image border."""
    gh = len(mask)
    gw = len(mask[0])
    ext = [[False] * gw for _ in range(gh)]
    stack: list[tuple[int, int]] = []

    for x in range(gw):
        if not mask[0][x] and not ext[0][x]:
            ext[0][x] = True
            stack.append((x, 0))
        if not mask[gh - 1][x] and not ext[gh - 1][x]:
            ext[gh - 1][x] = True
            stack.append((x, gh - 1))
    for y in range(gh):
        if not mask[y][0] and not ext[y][0]:
            ext[y][0] = True
            stack.append((0, y))
        if not mask[y][gw - 1] and not ext[y][gw - 1]:
            ext[y][gw - 1] = True
            stack.append((gw - 1, y))

    while stack:
        x, y = stack.pop()
        if x > 0 and not mask[y][x - 1] and not ext[y][x - 1]:
            ext[y][x - 1] = True
            stack.append((x - 1, y))
        if x + 1 < gw and not mask[y][x + 1] and not ext[y][x + 1]:
            ext[y][x + 1] = True
            stack.append((x + 1, y))
        if y > 0 and not mask[y - 1][x] and not ext[y - 1][x]:
            ext[y - 1][x] = True
            stack.append((x, y - 1))
        if y + 1 < gh and not mask[y + 1][x] and not ext[y + 1][x]:
            ext[y + 1][x] = True
            stack.append((x, y + 1))

    return ext


def _bbox(mask: list[list[bool]]) -> tuple[int, int, int, int]:
    gh = len(mask)
    gw = len(mask[0])
    min_x, max_x, min_y, max_y = gw, 0, gh, 0
    for y in range(gh):
        row = mask[y]
        for x in range(gw):
            if row[x]:
                if x < min_x:
                    min_x = x
                if x > max_x:
                    max_x = x
                if y < min_y:
                    min_y = y
                if y > max_y:
                    max_y = y
    return min_x, min_y, max(1, max_x - min_x), max(1, max_y - min_y)


def _floyd_steinberg_serpentine(buf: list[list[float]]) -> list[tuple[int, int]]:
    """Convert a 2D [0..1] intensity buffer into 1-bit stipple points using serpentine Floyd-Steinberg."""
    gh = len(buf)
    gw = len(buf[0])
    work = [row[:] for row in buf]
    pts: list[tuple[int, int]] = []

    for y in range(gh):
        even = y % 2 == 0
        xs = range(gw) if even else range(gw - 1, -1, -1)
        step = 1 if even else -1
        for x in xs:
            old = work[y][x]
            new = 1.0 if old >= 0.5 else 0.0
            if new > 0.5:
                pts.append((x, y))
            err = old - new
            nx = x + step
            if 0 <= nx < gw:
                work[y][nx] += err * (7.0 / 16.0)
            if y + 1 < gh:
                px = x - step
                if 0 <= px < gw:
                    work[y + 1][px] += err * (3.0 / 16.0)
                work[y + 1][x] += err * (5.0 / 16.0)
                if 0 <= nx < gw:
                    work[y + 1][nx] += err * (1.0 / 16.0)
    return pts


def _scale_interior_to_range(
    raw: list[list[float]],
    is_edge: list[list[bool]],
    min_pts: int = 2700,
    max_pts: int = 3800,
) -> list[tuple[int, int]]:
    """Adjust interior density so serpentine Floyd-Steinberg stays crisp and within [min_pts, max_pts]."""
    pts = _floyd_steinberg_serpentine(raw)
    if min_pts <= len(pts) <= max_pts:
        return pts

    gh = len(raw)
    gw = len(raw[0])
    target = (min_pts + max_pts) * 0.5
    lo, hi = 0.15, 2.5
    best = pts

    for _ in range(12):
        mid = (lo + hi) * 0.5
        buf = [[0.0] * gw for _ in range(gh)]
        for y in range(gh):
            r_row = raw[y]
            e_row = is_edge[y]
            b_row = buf[y]
            for x in range(gw):
                v = r_row[x]
                if v <= 0.0:
                    continue
                b_row[x] = max(0.94, v) if e_row[x] else _clamp(v * mid, 0.0, 0.92)
        cur = _floyd_steinberg_serpentine(buf)
        if abs(len(cur) - target) < abs(len(best) - target):
            best = cur
        if len(cur) > target:
            hi = mid
        else:
            lo = mid

    return best


def _build_linux_scene(gw: int, gh: int) -> list[tuple[int, int]]:
    polys = _parse_svg_path_to_polygons(_FA_LINUX_D, 16)
    mask = _rasterize_even_odd(polys, _FA_LINUX_VB, gw, gh, float(gw), 216.0)
    dist = _chamfer_distance(mask)
    ext = _flood_exterior(mask)
    min_x, min_y, bw, bh = _bbox(mask)

    hole_mask = [[(not mask[y][x]) and (not ext[y][x]) for x in range(gw)] for y in range(gh)]
    hole_dist = _chamfer_distance(hole_mask)

    raw = [[0.0] * gw for _ in range(gh)]
    is_edge = [[False] * gw for _ in range(gh)]

    for y in range(gh):
        ny = (y - min_y) / bh
        for x in range(gw):
            nx = (x - min_x) / bw
            if mask[y][x]:
                if dist[y][x] <= 1.5:
                    raw[y][x] = 0.96
                    is_edge[y][x] = True
                else:
                    light = (1.0 - nx) * 0.48 + (1.0 - ny) * 0.52
                    shade = math.pow(_clamp(1.0 - light, 0.0, 1.0), 1.4)
                    raw[y][x] = _clamp(0.18 + 0.68 * shade + 0.12 * min(1.0, dist[y][x] / 9.0), 0.12, 0.90)
            elif hole_mask[y][x]:
                if ny < 0.235:
                    raw[y][x] = 0.0
                elif 0.21 <= ny <= 0.355 and 0.30 <= nx <= 0.68:
                    raw[y][x] = 0.18 + 0.26 * ((ny - 0.21) / 0.145)
                elif ny > 0.68 and (nx < 0.45 or nx > 0.54):
                    raw[y][x] = _clamp(0.18 + 0.24 * ((ny - 0.68) / 0.32) + 0.06 * math.sin(nx * 45.0), 0.10, 0.50)
                else:
                    hd = hole_dist[y][x]
                    raw[y][x] = 0.24 * (1.0 - hd / 5.5) if hd <= 5.0 else 0.0

    return _scale_interior_to_range(raw, is_edge)


def _build_windows_scene(gw: int, gh: int) -> list[tuple[int, int]]:
    polys = _parse_svg_path_to_polygons(_FA_WINDOWS_D, 16)
    mask = _rasterize_even_odd(polys, _FA_WINDOWS_VB, gw, gh, 192.0, 196.0)
    dist = _chamfer_distance(mask)
    min_x, min_y, bw, bh = _bbox(mask)

    raw = [[0.0] * gw for _ in range(gh)]
    is_edge = [[False] * gw for _ in range(gh)]

    for y in range(gh):
        ny = (y - min_y) / bh
        for x in range(gw):
            if not mask[y][x]:
                continue
            if dist[y][x] <= 1.5:
                raw[y][x] = 0.96
                is_edge[y][x] = True
            else:
                nx = (x - min_x) / bw
                base = 0.58 - 0.50 * (nx * 0.55 + ny * 0.45)
                ribbon = 0.55 * math.pow(max(0.0, 1.0 - abs((nx + ny) - 0.90) / 0.20), 1.6)
                edge_glow = 0.12 if dist[y][x] <= 3.5 else 0.0
                raw[y][x] = _clamp(base + ribbon + edge_glow, 0.06, 0.92)

    return _scale_interior_to_range(raw, is_edge)


def _build_code_scene(gw: int, gh: int) -> list[tuple[int, int]]:
    polys = _parse_svg_path_to_polygons(_FA_CODE_D, 16)
    mask = _rasterize_even_odd(polys, _FA_CODE_VB, gw, gh, 224.0, 180.0)
    dist = _chamfer_distance(mask)

    raw = [[0.0] * gw for _ in range(gh)]
    is_edge = [[False] * gw for _ in range(gh)]

    for y in range(gh):
        for x in range(gw):
            if not mask[y][x]:
                continue
            if dist[y][x] <= 1.5:
                raw[y][x] = 0.96
                is_edge[y][x] = True
            else:
                gx = dist[y][min(gw - 1, x + 1)] - dist[y][max(0, x - 1)]
                gy = dist[min(gh - 1, y + 1)][x] - dist[max(0, y - 1)][x]
                bevel = _clamp((gx * 0.65 + gy * 0.75) / 2.2, -1.0, 1.0)
                ridge = 0.22 if dist[y][x] >= 6.2 else 0.0
                raw[y][x] = _clamp(0.46 + 0.26 * bevel + ridge, 0.22, 0.90)

    return _scale_interior_to_range(raw, is_edge)


def _build_python_scene(gw: int, gh: int) -> list[tuple[int, int]]:
    polys_bot = _parse_svg_path_to_polygons(_FA_PYTHON_BOT_D, 16)
    polys_top = _parse_svg_path_to_polygons(_FA_PYTHON_TOP_D, 16)
    mask_bot = _rasterize_even_odd(polys_bot, _FA_PYTHON_VB, gw, gh, float(gw), 204.0)
    mask_top = _rasterize_even_odd(polys_top, _FA_PYTHON_VB, gw, gh, float(gw), 204.0)
    dist_bot = _chamfer_distance(mask_bot)
    dist_top = _chamfer_distance(mask_top)

    raw = [[0.0] * gw for _ in range(gh)]
    is_edge = [[False] * gw for _ in range(gh)]

    for y in range(gh):
        for x in range(gw):
            if mask_top[y][x]:
                if dist_top[y][x] <= 1.5:
                    raw[y][x] = 0.96
                    is_edge[y][x] = True
                else:
                    raw[y][x] = _clamp(0.46 + 0.42 * min(1.0, dist_top[y][x] / 8.0), 0.42, 0.90)
            elif mask_bot[y][x]:
                if dist_bot[y][x] <= 1.5:
                    raw[y][x] = 0.96
                    is_edge[y][x] = True
                else:
                    raw[y][x] = _clamp(0.12 + 0.20 * min(1.0, dist_bot[y][x] / 10.0), 0.10, 0.34)

    return _scale_interior_to_range(raw, is_edge)


def _serpentine_sort(pts: list[tuple[int, int]], bands: int = 20) -> list[tuple[int, int]]:
    """Sort 2D points into serpentine horizontal bands to minimize particle crossing."""
    if not pts:
        return []
    min_x = min(p[0] for p in pts)
    max_x = max(p[0] for p in pts)
    min_y = min(p[1] for p in pts)
    max_y = max(p[1] for p in pts)
    rx = max(1, max_x - min_x)
    ry = max(1, max_y - min_y)

    def sort_key(p: tuple[int, int]) -> tuple[int, float]:
        band = min(bands - 1, int(((p[1] - min_y) / ry) * bands))
        nx = (p[0] - min_x) / rx
        return (band, nx if band % 2 == 0 else -nx)

    return sorted(pts, key=sort_key)


def _rle_path(pts: list[tuple[int, int]], ox: int, oy: int) -> str:
    """Pack integer pixels into a single run-length-encoded horizontal SVG path."""
    ordered = sorted(pts, key=lambda p: (p[1], p[0]))
    cmds: list[str] = []
    i = 0
    n = len(ordered)
    while i < n:
        x0, y = ordered[i]
        run = 1
        while i + run < n and ordered[i + run][1] == y and ordered[i + run][0] == x0 + run:
            run += 1
        cmds.append(f"M{ox + x0} {oy + y}h{run}")
        i += run
    return "".join(cmds)


@lru_cache(maxsize=1)
def _get_morph_data() -> tuple[list[list[tuple[int, int]]], list[str], int]:
    """Generate and cache traveling particles, RLE resting detail paths, and avg point count."""
    scenes_full = (
        _serpentine_sort(_build_linux_scene(_GW, _GH), bands=20),
        _serpentine_sort(_build_windows_scene(_GW, _GH), bands=20),
        _serpentine_sort(_build_code_scene(_GW, _GH), bands=20),
        _serpentine_sort(_build_python_scene(_GW, _GH), bands=20),
    )

    travel: list[list[tuple[int, int]]] = []
    rest_paths: list[str] = []
    total_sum = 0

    for pts in scenes_full:
        n = len(pts)
        total_sum += n
        idx_set = {(i * n) // _N_TRAVEL for i in range(_N_TRAVEL)}
        tr = [pts[(i * n) // _N_TRAVEL] for i in range(_N_TRAVEL)]
        rs = [pts[i] for i in range(n) if i not in idx_set]
        travel.append(tr)
        rest_paths.append(_rle_path(rs, _STAGE_ORIGIN_X, _STAGE_ORIGIN_Y))

    avg_pts = round(total_sum / len(scenes_full))
    return travel, rest_paths, avg_pts


def render_hero(
    profile: dict[str, Any],
    theme: dict[str, Any],
    github_data: dict[str, Any] | None = None,
) -> str:
    """Render Developer Universe Hero SVG with 2-layer volumetric 1-bit stipple morph."""
    w, h = 1200, 380
    t = theme
    accent = t["accent"]
    specialties = " · ".join(profile["specialties"])

    signals = (github_data or {}).get("signals")
    if signals:
        status_text = (
            f"{profile['location'].lower()} · {format_number(signals['total_contributions'])} "
            f"contributions (12m) · {signals['public_repos']} public repos"
        )
    else:
        status_text = f"{profile['location'].lower()} · web engineering · automation"

    travel, rest_paths, avg_pts = _get_morph_data()
    s0, s1, s2, s3 = travel

    rest_anims = (
        ("0;.168;.196;.972;1", ".92;.92;0;0;.92", ".92", "0 0;0 0;4 -3;4 -3;0 0"),
        ("0;.222;.25;.418;.446;1", "0;0;.92;.92;0;0", "0", "-4 2;-4 2;0 0;0 0;4 -2;4 -2"),
        ("0;.472;.5;.668;.696;1", "0;0;.92;.92;0;0", "0", "3 3;3 3;0 0;0 0;-3 -3;-3 -3"),
        ("0;.722;.75;.918;.946;1", "0;0;.92;.92;0;0", "0", "-3 -3;-3 -3;0 0;0 0;4 2;4 2"),
    )

    detail_lines: list[str] = []
    for k in range(4):
        kt, op, init_op, drift = rest_anims[k]
        detail_lines.append(
            f'      <path d="{rest_paths[k]}" fill="none" stroke="{accent}" stroke-width="1.45" opacity="{init_op}">'
            f'<animateTransform attributeName="transform" type="translate" dur="{_ANIM_DUR}" '
            f'repeatCount="indefinite" calcMode="linear" keyTimes="{kt}" values="{drift}"/>'
            f'<animate attributeName="opacity" dur="{_ANIM_DUR}" repeatCount="indefinite" '
            f'calcMode="linear" keyTimes="{kt}" values="{op}"/></path>'
        )

    particle_lines: list[str] = []
    for i in range(_N_TRAVEL):
        x0 = _STAGE_ORIGIN_X + s0[i][0]
        y0 = _STAGE_ORIGIN_Y + s0[i][1]
        x1 = _STAGE_ORIGIN_X + s1[i][0]
        y1 = _STAGE_ORIGIN_Y + s1[i][1]
        x2 = _STAGE_ORIGIN_X + s2[i][0]
        y2 = _STAGE_ORIGIN_Y + s2[i][1]
        x3 = _STAGE_ORIGIN_X + s3[i][0]
        y3 = _STAGE_ORIGIN_Y + s3[i][1]
        vals = (
            f"{x0} {y0};{x0} {y0};{x1} {y1};{x1} {y1};"
            f"{x2} {y2};{x2} {y2};{x3} {y3};{x3} {y3};{x0} {y0}"
        )
        particle_lines.append(
            f'      <path d="{_PARTICLE_D}" fill="{accent}" opacity=".95">'
            f'<animateTransform attributeName="transform" type="translate" dur="{_ANIM_DUR}" '
            f'repeatCount="indefinite" calcMode="linear" keyTimes="{_ANIM_KEYTIMES_TRAVEL}" '
            f'values="{vals}"/></path>'
        )

    label_specs = (
        ("LINUX", 248, "0;.178;.20;.96;1", "1;1;.32;.32;1", "1"),
        ("WINDOWS", 298, "0;.23;.25;.428;.45;1", ".32;.32;1;1;.32;.32", ".32"),
        ("DEV", 342, "0;.48;.5;.678;.70;1", ".32;.32;1;1;.32;.32", ".32"),
        ("PYTHON", 400, "0;.73;.75;.928;.95;1", ".32;.32;1;1;.32;.32", ".32"),
    )
    label_lines = [
        f'    <text x="{lx}" y="314" text-anchor="end" fill="{accent}" font-family="{FONT_MONO}" '
        f'font-size="9.2" font-weight="700" opacity="{init_op}">{text}'
        f'<animate attributeName="opacity" dur="{_ANIM_DUR}" repeatCount="indefinite" '
        f'calcMode="linear" keyTimes="{kt}" values="{op}"/></text>'
        for text, lx, kt, op, init_op in label_specs
    ]

    parts = [
        svg_open(
            w,
            h,
            f"{profile['name']} — {profile['title']}",
            f"Developer Universe identity card for {profile['name']} with volumetric 1-bit stippled Linux, Windows, DEV </>, and Python morphing.",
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
        f'      <stop offset="0%" stop-color="{t["surface"]}" stop-opacity="0.92" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0.98" />',
        "    </linearGradient>",
        '    <radialGradient id="hero-glow" cx="50%" cy="50%" r="50%">',
        f'      <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.16" />',
        f'      <stop offset="65%" stop-color="{t["primary"]}" stop-opacity="0.05" />',
        f'      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0" />',
        "    </radialGradient>",
        '    <pattern id="hero-grid" width="36" height="36" patternUnits="userSpaceOnUse">',
        f'      <path d="M 36 0 L 0 0 0 36" fill="none" stroke="{t["grid"]}" stroke-width="0.9" stroke-opacity="0.45" />',
        "    </pattern>",
        '    <clipPath id="stage-clip">',
        '      <rect x="16" y="44" width="384" height="260" rx="3" />',
        "    </clipPath>",
        "  </defs>",
        "",
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#hero-bg)" stroke="{t["border"]}" stroke-width="1.5" />',
        f'  <rect x="2" y="2" width="{w - 4}" height="{h - 4}" rx="18" fill="url(#hero-grid)" />',
        '  <circle cx="942" cy="190" r="245" fill="url(#hero-glow)">',
        '    <animate attributeName="r" values="220;255;220" dur="6s" repeatCount="indefinite" />',
        "  </circle>",
        "",
        "  <!-- Subtle Circuit Traces -->",
        f'  <path d="M 114 86 H 684 L 716 118 H 734" fill="none" stroke="{t["secondary"]}" stroke-width="1" opacity="0.28" />',
        f'  <path d="M 526 310 H 684 L 716 278 H 734" fill="none" stroke="{t["secondary"]}" stroke-width="1" opacity="0.28" />',
        f'  <circle cx="716" cy="118" r="2.5" fill="{t["accent"]}" opacity="0.85" />',
        f'  <circle cx="716" cy="278" r="2.5" fill="{t["secondary"]}" opacity="0.85" />',
        "",
        "  <!-- Unified Cyan/Blue HUD Corner Brackets -->",
        f'  <path d="M 18 42 V 18 H 42" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M {w - 42} 18 H {w - 18} V 42" fill="none" stroke="{t["accent"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M 18 {h - 42} V {h - 18} H 42" fill="none" stroke="{t["secondary"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        f'  <path d="M {w - 42} {h - 18} H {w - 18} V {h - 42}" fill="none" stroke="{t["secondary"]}" stroke-width="1.8" stroke-linecap="round" opacity="0.75" />',
        "",
        "  <!-- Monogram Emblem with Orbital Ring -->",
        '  <g transform="translate(54, 58)">',
        f'    <circle cx="28" cy="28" r="31" fill="none" stroke="{t["accent"]}" stroke-width="1" stroke-dasharray="6 8" opacity="0.65">',
        '      <animateTransform attributeName="transform" type="rotate" from="0 28 28" to="360 28 28" dur="18s" repeatCount="indefinite" />',
        "    </circle>",
        f'    <rect x="2" y="2" width="52" height="52" rx="14" fill="{t["surface_elevated"]}" stroke="url(#hero-accent)" stroke-width="1.8" />',
        f'    <text x="28" y="35" text-anchor="middle" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="21" font-weight="700">{esc(profile["monogram"])}</text>',
        "  </g>",
        "",
        "  <!-- Identity -->",
        f'  <text x="128" y="80" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12" font-weight="600" letter-spacing="1.4">DEVELOPER UNIVERSE · @{esc(profile["username"])}</text>',
        f'  <text x="128" y="106" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="13.5">{esc(profile["location"])}</text>',
        "",
        f'  <text x="54" y="170" fill="{t["text_primary"]}" font-family="{FONT_SANS}" font-size="50" font-weight="700" letter-spacing="-0.8">{esc(profile["name"])}</text>',
        f'  <rect x="54" y="182" width="128" height="3" rx="1.5" fill="url(#hero-accent)" />',
        f'  <text x="54" y="216" fill="{t["secondary"]}" font-family="{FONT_SANS}" font-size="22" font-weight="600">{esc(profile["title"])}</text>',
        f'  <text x="54" y="242" fill="{t["accent"]}" font-family="{FONT_SANS}" font-size="15.5" font-weight="500">{esc(specialties)}</text>',
        f'  <text x="54" y="270" fill="{t["text_secondary"]}" font-family="{FONT_SANS}" font-size="14.5">{esc(profile["tagline"])}</text>',
        "",
        "  <!-- Chamfered HUD Status Bar -->",
        '  <g transform="translate(54, 292)">',
        f'    <polygon points="8,0 462,0 470,8 470,26 462,34 8,34 0,26 0,8" fill="{t["surface_elevated"]}" stroke="{t["border"]}" stroke-width="1.2" />',
        f'    <rect x="0" y="7" width="3" height="20" fill="{t["accent"]}" />',
        f'    <circle cx="20" cy="17" r="4" fill="{t["accent"]}">',
        '      <animate attributeName="opacity" values="0.35;1;0.35" dur="2.2s" repeatCount="indefinite" />',
        "    </circle>",
        f'    <text x="34" y="21" fill="{t["text_primary"]}" font-family="{FONT_MONO}" font-size="12.5">{esc(status_text)}</text>',
        "  </g>",
        "",
        "  <!-- Right Holo-Stage: VISUAL.MAP 2-Layer Volumetric 1-BIT Morph -->",
        '  <g transform="translate(734, 28)">',
        f'    <rect x="0" y="0" width="416" height="324" rx="8" fill="url(#stage-bg)" stroke="{t["border"]}" stroke-width="1.4" />',
        f'    <line x1="28" y1="0" x2="128" y2="0" stroke="{t["accent"]}" stroke-width="2" opacity="0.85" />',
        f'    <line x1="288" y1="0" x2="388" y2="0" stroke="{t["accent"]}" stroke-width="2" opacity="0.85" />',
        f'    <line x1="28" y1="324" x2="128" y2="324" stroke="{t["secondary"]}" stroke-width="1.8" opacity="0.75" />',
        f'    <line x1="288" y1="324" x2="388" y2="324" stroke="{t["secondary"]}" stroke-width="1.8" opacity="0.75" />',
        f'    <line x1="0" y1="34" x2="416" y2="34" stroke="{t["border"]}" stroke-width="1" />',
        f'    <text x="16" y="22" fill="{t["accent"]}" font-family="{FONT_MONO}" font-size="12.5" font-weight="700" letter-spacing="1.2">VISUAL.MAP</text>',
        f'    <text x="400" y="22" text-anchor="end" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="10.5">{_GW}×{_GH} / 1-BIT</text>',
        f'    <path d="M16 57V46h11M400 57V46h-11M16 289v11h11M400 289v11h-11" fill="none" stroke="{t["accent"]}" stroke-width="1.2" opacity="0.55" />',
        '    <g clip-path="url(#stage-clip)" shape-rendering="crispEdges">',
        *detail_lines,
        *particle_lines,
        "    </g>",
        f'    <text x="16" y="314" fill="{t["text_secondary"]}" font-family="{FONT_MONO}" font-size="9.5">PTS {avg_pts} · FS/SERPENTINE</text>',
        *label_lines,
        "  </g>",
        "</svg>",
    ]
    return "\n".join(parts) + "\n"
